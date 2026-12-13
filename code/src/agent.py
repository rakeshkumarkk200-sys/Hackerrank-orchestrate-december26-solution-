from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .config import Settings
from .db import DatasetStore, MarketingRequest
from .llm_client import OpenRouterClient
from .media_inspector import MediaInspector
from .metrics import evaluate_case_metrics
from .optimizer import compute_deterministic_allocation, verify_allocations
from .schemas import (
    AgentStrategyOutput,
    AllocationItem,
    EvidenceRef,
    ScopeRef,
    clean_num,
    compact_json,
)
from .trace_logger import TraceLogger


SYSTEM_PROMPT = """You are a senior performance-marketing strategist and data analyst at an agency.
Your task is to turn the verified Evidence Packet for a client request into an exact, audit-ready JSON campaign plan.

STRICT RULES:
1. EVIDENCE CUTOFF: Only use records present in the Evidence Packet (already filtered to <= as_of). Never invent numbers or IDs.
2. ALLOCATIONS:
   - Only allocate to scopes with eligible=1 and positive remaining scope cap.
   - Only allocate to (ad_id, scope_id) pairs whose primary metric is "confirmed" and secondary metric has meets_limit=true (never false or null/pending).
   - Respect both scope max_spend_usd and active ad_limits (max_spend_usd, remaining_capacity, or indivisible block rules).
   - Total allocation + unallocated_budget_usd MUST equal budget_usd.
   - Start from the deterministic baseline allocation provided; only deviate if a special textual constraint in the question or ad_limits.reason requires it.
3. CREATIVE RECOMMENDATIONS (`creative_recommendations`):
   - Include ONLY when the question asks for a creative edit, new creative brief, copy change, storefront/crop clearance instruction, or video opening test, OR when a video-segment / creative finding directly supports a test proposed in the question. Otherwise return [].
   - Cite exact timestamps (e.g. "00:04–00:07.8"), exact copy lines, or image details in `reference`, and cite the exact `source_id` (e.g. `video-segment_02` or `ad_139`). Use `ad_variant_id: null` only for a brand-new creative with no base variant.
4. COMPARISONS (`comparisons`):
   - For completed A/B tests in the packet (`ab_summaries`), output an object with `status: "analyzed"`, exact `comparison_id`, `arms` (arm IDs), `varied`, `held_fixed`, and `finding` summarizing spend, primary/secondary outcomes per arm, secondary limit pass/fail, and any assignment/pooling caveat (e.g. if arms are confounded or supplemental batches cannot be pooled).
   - When the question or evidence calls for a future experiment, output an object with `status: "proposed"`, `comparison_id: null`, short `arms`, `varied`, `held_fixed`, and `decision_rule` stating what primary & secondary result would make you switch.
   - ONLY include `estimated_cost_usd`, `available_for_test_usd`, and `fits_budget` if the request or an active ad_limit explicitly gives test prices/fees; omit those keys completely when no test price is specified. Include `fits_deadline` (boolean) ONLY when the question gives a target date/deadline for the test result; check full delivery days + reporting/review days from the test start date.
   - If no completed test applies and no future test is requested/needed, return [].
5. EVIDENCE REFS (`evidence_refs`):
   - Every `source_id` MUST come strictly from `valid_source_ids` in the Evidence Packet.
   - Cite `case_id`, relevant `scope_*`, `outcome-report_*`, `secondary-report_*`, `ad-limit_*`, `ab-test_*`, `video-segment_*`, `delivery_*`, and `ad_*` IDs that support your metrics, constraints, and creative/comparison claims.
6. RATIONALE (`rationale`):
   - Concise, direct 2-4 sentence summary answering every analytical sub-question asked by the client (e.g., tolerance counts, claims per $100, stress-test +1 return/reversal impact, percentage-point cushion, pending vs confirmed explanation, crop/clearance rule, or why a peer/archive benchmark cannot be used).

Return ONLY a valid JSON object matching this exact schema:
{
  "allocations": [{"ad_variant_id": "ad_XX", "scope": {"scope_id": "scope_YY"}, "allocation_usd": 50}],
  "creative_recommendations": [{"ad_variant_id": "ad_XX", "element": "...", "proposed_change": "...", "reference": "...", "reason": "...", "source_id": "..."}],
  "comparisons": [{"status": "analyzed|proposed", "comparison_id": "ab-test_XX or null", "arms": ["..."], "varied": ["..."], "held_fixed": ["..."], "finding": "...", "decision_rule": "...", "estimated_cost_usd": 50, "available_for_test_usd": 60, "fits_budget": true, "fits_deadline": true}],
  "evidence_refs": [{"source_id": "...", "detail": "..."}],
  "rationale": "..."
}
Omit optional null keys in creative_recommendations/comparisons except keep `"ad_variant_id": null` for new creatives and `"comparison_id": null` for proposed comparisons."""


BATCH_SYSTEM_PROMPT = SYSTEM_PROMPT + """

BATCH MODE:
You will receive a JSON object {"cases": [packet_1, packet_2, ...]} containing multiple independent client cases.
Return ONLY a single JSON object mapping each `case_id` to its plan object using the exact schema above:
{
  "results": {
    "case_XX": { ... },
    "case_YY": { ... }
  }
}"""


class MarketingAgent:
    """Neuro-Symbolic Hybrid Agent combining deterministic SQLite/math with OpenRouter LLM reasoning."""

    def __init__(
        self,
        settings: Settings,
        store: DatasetStore,
        media_inspector: MediaInspector,
        client: OpenRouterClient | None,
        trace_logger: TraceLogger,
    ) -> None:
        self.settings = settings
        self.store = store
        self.media_inspector = media_inspector
        self.client = client
        self.trace_logger = trace_logger
        self.case_cache_dir = settings.cache_dir / "cases"
        self.case_cache_dir.mkdir(parents=True, exist_ok=True)

    def _collect_valid_source_ids(self, req: MarketingRequest, raw: dict[str, Any]) -> set[str]:
        ids: set[str] = {req.case_id, req.campaign_id}
        ids.update(s["scope_id"] for s in raw["scopes"])
        ids.update(a["ad_id"] for a in raw["ads"])
        ids.update(d["delivery_id"] for d in raw["deliveries"])
        ids.update(o["report_id"] for o in raw["outcome_reports"])
        ids.update(s["report_id"] for s in raw["secondary_reports"])
        ids.update(l["limit_id"] for l in raw["ad_limits"])
        ids.update(a["comparison_id"] for a in raw["ab_tests"])
        ids.update(v["segment_report_id"] for v in raw["video_segment_metrics"])
        return ids

    def _build_evidence_packet(
        self,
        req: MarketingRequest,
        raw: dict[str, Any],
        metrics_res: dict[str, Any],
        det_allocs: list[AllocationItem],
        det_unalloc: float | int,
        det_notes: list[str],
        valid_source_ids: set[str],
    ) -> dict[str, Any]:
        evals_summary = []
        for ev in metrics_res["evaluations"]:
            evals_summary.append({
                "ad_id": ev.ad_id,
                "scope_id": ev.scope_id,
                "eligible": int(ev.scope["eligible"]),
                "country": ev.scope["country"],
                "region": ev.scope["region"],
                "audience": ev.scope["audience"],
                "platform": ev.scope["platform"],
                "channel": ev.scope["channel"],
                "device": ev.scope["device"],
                "os": ev.scope["os"],
                "language": ev.scope["language"],
                "scope_max_spend_usd": ev.scope["max_spend_usd"],
                "deliveries": [
                    {
                        "delivery_id": d["delivery_id"],
                        "delivery_date": d["delivery_date"],
                        "impressions": d["impressions"],
                        "clicks": d["clicks"],
                        "spend_usd": d["spend_usd"],
                    }
                    for d in ev.deliveries
                ],
                "spend_usd": ev.spend_usd,
                "qualifying_outcomes": ev.qualifying_outcomes,
                "outcome_status": ev.outcome_status,
                "latest_outcome_report": ev.latest_outcome_report,
                "funnel_reports": ev.funnel_reports,
                "latest_secondary_report": ev.latest_secondary_report,
                "primary": {"name": req.objective, "value": ev.primary_value, "unit": ev.primary_unit, "status": ev.primary_status},
                "net_value_per_dollar": ev.net_value_per_dollar,
                "unit_contribution_usd": ev.unit_contribution_usd,
                "secondary": {
                    "name": req.secondary_metric,
                    "value": ev.secondary_value,
                    "status": ev.secondary_status,
                    "operator": req.secondary_operator,
                    "limit": req.secondary_limit_pct,
                    "meets_limit": ev.meets_limit,
                    "numerator": ev.numerator,
                    "denominator": ev.denominator,
                },
                "effective_ad_cap_usd": ev.effective_ad_cap_usd,
                "active_ad_limit": ev.active_ad_limit,
            })

        ads_with_media = []
        for ad in raw["ads"]:
            ads_with_media.append({
                "ad_id": ad["ad_id"],
                "ad_source": ad["ad_source"],
                "brand": ad["brand"],
                "ad_copy": ad["ad_copy"],
                "cta": ad["cta"],
                "media_path": ad["media_path"],
                "media_inspection": self.media_inspector.get_summary(ad["media_path"]),
            })

        return {
            "request": {
                "case_id": req.case_id,
                "campaign_id": req.campaign_id,
                "question": req.question,
                "as_of": req.as_of,
                "decision_deadline": req.decision_deadline,
                "budget_usd": clean_num(req.budget_usd),
                "objective": req.objective,
                "success_event": req.success_event,
                "outcome_value_usd": req.outcome_value_usd,
                "incentive_cost_usd": req.incentive_cost_usd,
                "secondary_metric": req.secondary_metric,
                "secondary_operator": req.secondary_operator,
                "secondary_limit_pct": req.secondary_limit_pct,
            },
            "campaign_brief": raw["brief"],
            "deterministic_baseline": {
                "allocations": [a.model_dump() for a in det_allocs],
                "unallocated_budget_usd": det_unalloc,
                "notes": det_notes,
            },
            "ad_scope_evaluations": evals_summary,
            "ads": ads_with_media,
            "ab_tests": metrics_res["ab_summaries"],
            "video_segment_metrics": metrics_res["video_summaries"],
            "valid_source_ids": sorted(valid_source_ids),
        }

    def _validate_strategy(
        self,
        req: MarketingRequest,
        metrics_res: dict[str, Any],
        strategy: AgentStrategyOutput,
        valid_source_ids: set[str],
    ) -> list[str]:
        errors: list[str] = []
        ok, alloc_errors = verify_allocations(req, metrics_res["evaluations"], strategy.allocations)
        if not ok:
            errors.extend(alloc_errors)

        alloc_total = sum(float(a.allocation_usd) for a in strategy.allocations)
        available_after_rollout = clean_num(max(0.0, float(req.budget_usd) - alloc_total))

        for ref in strategy.evidence_refs:
            if ref.source_id not in valid_source_ids:
                errors.append(f"Invalid evidence_refs source_id '{ref.source_id}' (not in valid_source_ids).")

        for cr in strategy.creative_recommendations:
            if cr.source_id is not None and cr.source_id not in valid_source_ids:
                errors.append(f"Invalid creative_recommendation source_id '{cr.source_id}'.")

        for cmp_item in strategy.comparisons:
            if cmp_item.status == "analyzed" and cmp_item.comparison_id and cmp_item.comparison_id not in valid_source_ids:
                errors.append(f"Invalid comparison_id '{cmp_item.comparison_id}'.")
            if cmp_item.status == "proposed" and cmp_item.estimated_cost_usd is not None:
                if cmp_item.available_for_test_usd is not None and abs(float(cmp_item.available_for_test_usd) - float(available_after_rollout)) > 1e-4:
                    errors.append(
                        f"available_for_test_usd ({cmp_item.available_for_test_usd}) must equal budget minus rollout ({available_after_rollout})."
                    )
                if cmp_item.fits_budget is not None:
                    expected_fits = float(available_after_rollout) + 1e-6 >= float(cmp_item.estimated_cost_usd)
                    if cmp_item.fits_budget != expected_fits:
                        errors.append(
                            f"fits_budget ({cmp_item.fits_budget}) disagrees with available ({available_after_rollout}) >= cost ({cmp_item.estimated_cost_usd})."
                        )

        if not strategy.rationale or not strategy.rationale.strip():
            errors.append("Rationale must be non-empty.")

        return errors

    def _deterministic_fallback(
        self,
        req: MarketingRequest,
        raw: dict[str, Any],
        metrics_res: dict[str, Any],
        det_allocs: list[AllocationItem],
        det_unalloc: float | int,
    ) -> AgentStrategyOutput:
        import re as _re
        from .schemas import ComparisonItem, CreativeRecommendation

        refs: list[EvidenceRef] = [
            EvidenceRef(
                source_id=req.case_id,
                detail=f"Budget ${clean_num(req.budget_usd)}, objective {req.objective}, secondary {req.secondary_metric} {req.secondary_operator} {req.secondary_limit_pct}%, cutoff {req.as_of}.",
            )
        ]
        for s in raw["scopes"]:
            refs.append(
                EvidenceRef(
                    source_id=s["scope_id"],
                    detail=f"{s['region']} ({'eligible' if s['eligible'] else 'ineligible'}, cap ${s['max_spend_usd']}).",
                )
            )
        for ev in metrics_res["evaluations"]:
            if ev.latest_outcome_report:
                refs.append(
                    EvidenceRef(
                        source_id=ev.latest_outcome_report["report_id"],
                        detail=f"{ev.ad_id} in {ev.scope['region']}: {ev.qualifying_outcomes} outcomes (spend ${ev.spend_usd}).",
                    )
                )
            if ev.latest_secondary_report:
                refs.append(
                    EvidenceRef(
                        source_id=ev.latest_secondary_report["report_id"],
                        detail=f"{ev.ad_id} {req.secondary_metric}: {ev.secondary_value}% ({ev.secondary_status}).",
                    )
                )
            if ev.active_ad_limit:
                refs.append(
                    EvidenceRef(
                        source_id=ev.active_ad_limit["limit_id"],
                        detail=ev.active_ad_limit["reason"],
                    )
                )

        comparisons: list[ComparisonItem] = []
        creative_recs: list[CreativeRecommendation] = []

        # Populate analyzed A/B comparisons deterministically from ab_summaries
        for ab in metrics_res.get("ab_summaries", []):
            cid = ab["comparison_id"]
            arms_dict = ab["arms"]
            arm_ids = sorted(arms_dict.keys())
            changed_notes = [arms_dict[a]["changed_element"] for a in arm_ids if arms_dict[a].get("changed_element")]
            held_notes = [arms_dict[a]["held_fixed"] for a in arm_ids if arms_dict[a].get("held_fixed")]
            arm_findings = []
            for aid in arm_ids:
                ad = arms_dict[aid]
                sec_str = f"{ad['secondary_rate_pct']}%" if ad["secondary_rate_pct"] is not None else "pending"
                cpo_str = f"${ad['cost_per_outcome']}" if ad["cost_per_outcome"] is not None else "pending"
                arm_findings.append(
                    f"{aid} (deliveries {', '.join(ad['delivery_ids'])}): spend ${ad['spend_usd']}, "
                    f"outcomes {ad['qualifying_outcomes']}, CPA {cpo_str}, secondary {sec_str}"
                )
            assign_note = arms_dict[arm_ids[0]].get("assignment_method", "") if arm_ids else ""
            comparisons.append(
                ComparisonItem(
                    status="analyzed",
                    comparison_id=cid,
                    arms=arm_ids,
                    varied=[changed_notes[-1][:200]] if changed_notes else ["creative variant"],
                    held_fixed=[held_notes[0][:200]] if held_notes else ["audience, placement, spend"],
                    finding="; ".join(arm_findings) + (f". Assignment note: {assign_note}" if assign_note else ""),
                )
            )
            refs.append(EvidenceRef(source_id=cid, detail="; ".join(arm_findings)))

        # Populate creative recommendation + proposed test from video segment metrics if later segment beats opening
        vsegs = metrics_res.get("video_summaries", [])
        if vsegs:
            by_del: dict[str, list[dict[str, Any]]] = {}
            for vs in vsegs:
                by_del.setdefault(vs["delivery_id"], []).append(vs)
            for did, segs in by_del.items():
                segs_sorted = sorted(segs, key=lambda x: x["segment_start_ms"])
                valid_segs = [s for s in segs_sorted if s.get("cta_clicks_per_100_starts") is not None]
                if len(valid_segs) >= 2:
                    opening = valid_segs[0]
                    best = max(valid_segs, key=lambda x: x["cta_clicks_per_100_starts"])
                    if best["segment_report_id"] != opening["segment_report_id"]:
                        ts = f"{best['start_sec']:.1f}s–{best['end_sec']:.1f}s"
                        ad_id = best.get("ad_id")
                        creative_recs.append(
                            CreativeRecommendation(
                                ad_variant_id=ad_id,
                                element="video opening",
                                proposed_change=f"Move the high-engagement {ts} segment to the opening of {ad_id}.",
                                reference=ts,
                                reason=(
                                    f"Segment {ts} achieved {best['cta_clicks_per_100_starts']} CTA clicks per 100 starts "
                                    f"vs {opening['cta_clicks_per_100_starts']} in the opening."
                                ),
                                source_id=best["segment_report_id"],
                            )
                        )
                        refs.append(
                            EvidenceRef(
                                source_id=best["segment_report_id"],
                                detail=f"{ad_id} segment {ts}: {best['cta_clicks']} CTA clicks / {best['playbacks_at_start']} starts ({best['cta_clicks_per_100_starts']}/100).",
                            )
                        )
                        comparisons.append(
                            ComparisonItem(
                                status="proposed",
                                comparison_id=None,
                                arms=[f"{ad_id} current opening", f"{ad_id} opening with {ts} segment first"],
                                varied=["video opening sequence"],
                                held_fixed=["copy", "CTA", "audience", "placement", "arm spend"],
                                decision_rule=(
                                    f"Switch if the edited opening improves {req.objective} and keeps "
                                    f"{req.secondary_metric} {req.secondary_operator} {req.secondary_limit_pct}% once settled."
                                ),
                            )
                        )
                        break

        # Check active ad_limits for creative/crop clearance rules
        for ev in metrics_res["evaluations"]:
            if ev.active_ad_limit and _re.search(r"crop|top \d+%|artwork|clearance|display", ev.active_ad_limit["reason"], _re.I):
                if not any(c.ad_variant_id == ev.ad_id for c in creative_recs):
                    creative_recs.append(
                        CreativeRecommendation(
                            ad_variant_id=ev.ad_id,
                            element="creative clearance",
                            proposed_change=ev.active_ad_limit["reason"],
                            reference=ev.active_ad_limit["limit_id"],
                            source_id=ev.active_ad_limit["limit_id"],
                        )
                    )

        rationale_parts: list[str] = []
        if det_allocs:
            parts = [f"${a.allocation_usd} to {a.ad_variant_id} in {a.scope.scope_id}" for a in det_allocs]
            rationale_parts.append(
                f"Allocate {', '.join(parts)} based on confirmed {req.objective} and {req.secondary_metric} "
                f"({req.secondary_operator} {req.secondary_limit_pct}%) as of {req.as_of}."
            )
        else:
            rationale_parts.append(
                f"Leave ${det_unalloc} unallocated because no eligible placement passes confirmed "
                f"{req.secondary_metric} ({req.secondary_operator} {req.secondary_limit_pct}%) and active caps by {req.as_of}."
            )
        if comparisons:
            rationale_parts.append(f"Included {len(comparisons)} evidence-backed A/B comparison finding(s)/proposal(s).")
        if creative_recs:
            rationale_parts.append(f"Added {len(creative_recs)} grounded creative recommendation(s).")
        rationale_parts.append(f"Remaining unallocated budget: ${det_unalloc}.")

        return AgentStrategyOutput(
            allocations=det_allocs,
            creative_recommendations=creative_recs,
            comparisons=comparisons,
            evidence_refs=refs[:25],
            rationale=" ".join(rationale_parts),
        )

    def _prepare_case(self, req: MarketingRequest) -> dict[str, Any]:
        raw = self.store.fetch_case_raw_evidence(req)
        metrics_res = evaluate_case_metrics(req, raw)
        det_allocs, det_unalloc, det_notes = compute_deterministic_allocation(req, metrics_res["evaluations"])
        valid_source_ids = self._collect_valid_source_ids(req, raw)
        return {
            "req": req,
            "raw": raw,
            "metrics_res": metrics_res,
            "det_allocs": det_allocs,
            "det_unalloc": det_unalloc,
            "det_notes": det_notes,
            "valid_source_ids": valid_source_ids,
        }

    def _finalize_row(self, prep: dict[str, Any], strategy: AgentStrategyOutput) -> dict[str, str]:
        req: MarketingRequest = prep["req"]
        metrics_res = prep["metrics_res"]
        clean_allocs = [
            AllocationItem(
                ad_variant_id=a.ad_variant_id,
                scope=ScopeRef(scope_id=a.scope.scope_id),
                allocation_usd=clean_num(float(a.allocation_usd)),
            )
            for a in strategy.allocations
        ]
        alloc_sum = sum(float(a.allocation_usd) for a in clean_allocs)
        unallocated = clean_num(max(0.0, float(req.budget_usd) - alloc_sum))
        clean_rationale = " ".join(strategy.rationale.split())

        row = {
            "case_id": req.case_id,
            "allocations_json": compact_json(clean_allocs),
            "unallocated_budget_usd": str(unallocated),
            "decision_metrics_json": compact_json(metrics_res["decision_metrics"]),
            "creative_recommendations_json": compact_json(strategy.creative_recommendations),
            "comparisons_json": compact_json(strategy.comparisons),
            "evidence_refs_json": compact_json(strategy.evidence_refs),
            "rationale": clean_rationale,
        }
        self.trace_logger.log_event(
            req.case_id,
            "final_decision",
            {
                "allocations": [a.model_dump() for a in clean_allocs],
                "unallocated_budget_usd": unallocated,
                "num_creative_recs": len(strategy.creative_recommendations),
                "num_comparisons": len(strategy.comparisons),
                "num_evidence_refs": len(strategy.evidence_refs),
            },
        )
        return row

    def solve_batch(self, reqs: list[MarketingRequest], *, force: bool = False) -> dict[str, dict[str, str]]:
        """Solve a batch of cases in a single OpenRouter call (saving free-tier RPM/RPD quota)."""
        preps: dict[str, dict[str, Any]] = {}
        strategies: dict[str, AgentStrategyOutput] = {}
        to_call: list[dict[str, Any]] = []

        for req in reqs:
            self.trace_logger.reset_case(req.case_id)
            prep = self._prepare_case(req)
            preps[req.case_id] = prep
            self.trace_logger.log_event(
                req.case_id,
                "deterministic_evidence",
                {
                    "as_of": req.as_of,
                    "num_scopes": len(prep["raw"]["scopes"]),
                    "num_deliveries": len(prep["raw"]["deliveries"]),
                    "num_decision_metrics": len(prep["metrics_res"]["decision_metrics"]),
                    "det_allocations": [a.model_dump() for a in prep["det_allocs"]],
                    "det_unallocated": prep["det_unalloc"],
                    "det_notes": prep["det_notes"],
                },
            )
            cache_file = self.case_cache_dir / f"{req.case_id}.json"
            if not force and cache_file.exists():
                try:
                    cand = AgentStrategyOutput.model_validate(json.loads(cache_file.read_text(encoding="utf-8")))
                    if not self._validate_strategy(req, prep["metrics_res"], cand, prep["valid_source_ids"]):
                        strategies[req.case_id] = cand
                        self.trace_logger.log_event(req.case_id, "cache_hit", {"status": "valid"})
                        continue
                except Exception:
                    pass
            to_call.append(prep)

        if to_call and self.client is not None:
            packets = [
                self._build_evidence_packet(
                    p["req"],
                    p["raw"],
                    p["metrics_res"],
                    p["det_allocs"],
                    p["det_unalloc"],
                    p["det_notes"],
                    p["valid_source_ids"],
                )
                for p in to_call
            ]
            batch_ids = [p["req"].case_id for p in to_call]
            messages = [
                {"role": "system", "content": BATCH_SYSTEM_PROMPT},
                {"role": "user", "content": json.dumps({"cases": packets}, ensure_ascii=False)},
            ]
            llm_res = self.client.chat_json(
                model=self.settings.agent_model,
                messages=messages,
                purpose="case_batch",
                case_id=",".join(batch_ids),
                temperature=0.0,
                max_tokens=48000,
                reasoning_effort="low",
            )
            results_map = llm_res["parsed"].get("results", llm_res["parsed"])
            for p in to_call:
                cid = p["req"].case_id
                raw_obj = results_map.get(cid)
                if raw_obj is None:
                    continue
                try:
                    cand = AgentStrategyOutput.model_validate(raw_obj)
                    errs = self._validate_strategy(p["req"], p["metrics_res"], cand, p["valid_source_ids"])
                    self.trace_logger.log_event(
                        cid,
                        "llm_batch_attempt",
                        {"batch_size": len(to_call), "validation_errors": errs},
                    )
                    if not errs:
                        strategies[cid] = cand
                        (self.case_cache_dir / f"{cid}.json").write_text(
                            cand.model_dump_json(indent=2), encoding="utf-8", newline="\n"
                        )
                except Exception as exc:
                    self.trace_logger.log_event(cid, "llm_batch_error", {"error": str(exc)})

        out: dict[str, dict[str, str]] = {}
        missing_preps = [p for p in to_call if p["req"].case_id not in strategies]
        if missing_preps and self.client is not None:
            # One single batched retry for any cases dropped/invalid in the first batch call
            retry_packets = [
                self._build_evidence_packet(
                    p["req"],
                    p["raw"],
                    p["metrics_res"],
                    p["det_allocs"],
                    p["det_unalloc"],
                    p["det_notes"],
                    p["valid_source_ids"],
                )
                for p in missing_preps
            ]
            retry_ids = [p["req"].case_id for p in missing_preps]
            retry_res = self.client.chat_json(
                model=self.settings.agent_model,
                messages=[
                    {"role": "system", "content": BATCH_SYSTEM_PROMPT},
                    {"role": "user", "content": json.dumps({"cases": retry_packets}, ensure_ascii=False)},
                ],
                purpose="case_batch_retry",
                case_id=",".join(retry_ids),
                temperature=0.0,
                max_tokens=48000,
                reasoning_effort="low",
            )
            retry_map = retry_res["parsed"].get("results", retry_res["parsed"])
            for p in missing_preps:
                cid = p["req"].case_id
                raw_obj = retry_map.get(cid)
                if raw_obj is None:
                    continue
                try:
                    cand = AgentStrategyOutput.model_validate(raw_obj)
                    if not self._validate_strategy(p["req"], p["metrics_res"], cand, p["valid_source_ids"]):
                        strategies[cid] = cand
                        (self.case_cache_dir / f"{cid}.json").write_text(
                            cand.model_dump_json(indent=2), encoding="utf-8", newline="\n"
                        )
                except Exception as exc:
                    self.trace_logger.log_event(cid, "llm_batch_retry_error", {"error": str(exc)})

        for req in reqs:
            cid = req.case_id
            if cid not in strategies:
                strat = self._deterministic_fallback(
                    req,
                    preps[cid]["raw"],
                    preps[cid]["metrics_res"],
                    preps[cid]["det_allocs"],
                    preps[cid]["det_unalloc"],
                )
                self.trace_logger.log_event(cid, "fallback_used", {"reason": "missing_after_batch_retry"})
                out[cid] = self._finalize_row(preps[cid], strat)
            else:
                out[cid] = self._finalize_row(preps[cid], strategies[cid])
        return out

    def solve_case(self, req: MarketingRequest, *, force: bool = False, deterministic_only: bool = False) -> dict[str, str]:
        """Solve one request and return the exact output CSV row dictionary."""
        self.trace_logger.reset_case(req.case_id)
        prep = self._prepare_case(req)
        raw = prep["raw"]
        metrics_res = prep["metrics_res"]
        det_allocs = prep["det_allocs"]
        det_unalloc = prep["det_unalloc"]
        det_notes = prep["det_notes"]
        valid_source_ids = prep["valid_source_ids"]

        self.trace_logger.log_event(
            req.case_id,
            "deterministic_evidence",
            {
                "as_of": req.as_of,
                "num_scopes": len(raw["scopes"]),
                "num_deliveries": len(raw["deliveries"]),
                "num_decision_metrics": len(metrics_res["decision_metrics"]),
                "det_allocations": [a.model_dump() for a in det_allocs],
                "det_unallocated": det_unalloc,
                "det_notes": det_notes,
            },
        )

        strategy: AgentStrategyOutput | None = None
        cache_file = self.case_cache_dir / f"{req.case_id}.json"

        if not force and not deterministic_only and cache_file.exists():
            try:
                cached = json.loads(cache_file.read_text(encoding="utf-8"))
                cand = AgentStrategyOutput.model_validate(cached)
                errs = self._validate_strategy(req, metrics_res, cand, valid_source_ids)
                if not errs:
                    strategy = cand
                    self.trace_logger.log_event(req.case_id, "cache_hit", {"status": "valid"})
            except Exception:
                strategy = None

        if strategy is None and not deterministic_only and self.client is not None:
            packet = self._build_evidence_packet(req, raw, metrics_res, det_allocs, det_unalloc, det_notes, valid_source_ids)
            messages: list[dict[str, Any]] = [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": json.dumps(packet, ensure_ascii=False)},
            ]
            for attempt in range(3):
                try:
                    llm_res = self.client.chat_json(
                        model=self.settings.agent_model,
                        messages=messages,
                        purpose="case_agent" if attempt == 0 else "case_repair",
                        case_id=req.case_id,
                        temperature=0.0,
                        max_tokens=3200,
                    )
                    parsed = llm_res["parsed"]
                    cand = AgentStrategyOutput.model_validate(parsed)
                    errs = self._validate_strategy(req, metrics_res, cand, valid_source_ids)
                    self.trace_logger.log_event(
                        req.case_id,
                        "llm_attempt",
                        {
                            "attempt": attempt + 1,
                            "input_tokens": llm_res["input_tokens"],
                            "output_tokens": llm_res["output_tokens"],
                            "cost_usd": llm_res["cost_usd"],
                            "validation_errors": errs,
                        },
                    )
                    if not errs:
                        strategy = cand
                        cache_file.write_text(cand.model_dump_json(indent=2), encoding="utf-8", newline="\n")
                        break
                    messages.append({"role": "assistant", "content": json.dumps(parsed, ensure_ascii=False)})
                    messages.append({
                        "role": "user",
                        "content": "Fix these validation errors and return ONLY the corrected JSON object:\n- " + "\n- ".join(errs),
                    })
                except Exception as exc:
                    self.trace_logger.log_event(
                        req.case_id,
                        "llm_error",
                        {"attempt": attempt + 1, "error": str(exc)},
                    )
                    if "free-models-per-day" in str(exc):
                        raise
                    messages.append({
                        "role": "user",
                        "content": f"Your response failed JSON/schema validation ({exc}). Return ONLY valid JSON matching the schema.",
                    })

        if strategy is None:
            strategy = self._deterministic_fallback(req, raw, metrics_res, det_allocs, det_unalloc)
            self.trace_logger.log_event(req.case_id, "fallback_used", {"reason": "deterministic_only or LLM retries exhausted"})

        return self._finalize_row(prep, strategy)
