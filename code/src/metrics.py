from __future__ import annotations

import re
from collections import defaultdict
from dataclasses import dataclass
from typing import Any

from .db import MarketingRequest
from .schemas import DecisionMetricItem, PrimaryMetric, ScopeRef, SecondaryMetric


@dataclass
class AdScopeEvaluation:
    ad_id: str
    scope_id: str
    scope: dict[str, Any]
    deliveries: list[dict[str, Any]]
    spend_usd: float
    qualifying_outcomes: int | None
    outcome_status: str
    latest_outcome_report: dict[str, Any] | None
    funnel_reports: list[dict[str, Any]]
    latest_secondary_report: dict[str, Any] | None
    primary_value: float | int | None
    primary_status: str
    primary_unit: str
    net_value_per_dollar: float | None
    unit_contribution_usd: float | None
    secondary_value: float | None
    secondary_status: str
    meets_limit: bool | None
    numerator: int | None
    denominator: int | None
    active_ad_limit: dict[str, Any] | None
    effective_ad_cap_usd: float | None
    all_ad_limits: list[dict[str, Any]]


def _extract_signed_contribution_from_text(text: str, ad_id: str) -> float | None:
    """Extract ad-specific or general signed contribution per qualifying unit from text."""
    if not text:
        return None
    # Pattern like "$22 per qualifying unit for ad_09 and $25 for ad_11"
    m_pair = re.findall(r"\$([0-9]+(?:\.[0-9]+)?)\s+(?:per qualifying (?:unit|order)\s+)?for\s+(ad_\d+)", text, re.I)
    for amt, aid in m_pair:
        if aid == ad_id:
            return float(amt)
    # Pattern like "Contribution is $9.20 per qualifying order"
    m_single = re.search(r"[Cc]ontribution\s+is\s+\$([0-9]+(?:\.[0-9]+)?)\s+per\s+qualifying", text)
    if m_single:
        return float(m_single.group(1))
    # Fallback pattern "$26 per qualifying unit/order"
    m_gen = re.search(r"\$([0-9]+(?:\.[0-9]+)?)\s+per\s+qualifying\s+(?:unit|order)", text, re.I)
    if m_gen:
        return float(m_gen.group(1))
    return None


def resolve_latest_reports(rows: list[dict[str, Any]], key_fields: tuple[str, ...]) -> dict[tuple[Any, ...], dict[str, Any]]:
    """Keep the latest report by (reported_on, report_id/limit_id) per composite key."""
    latest: dict[tuple[Any, ...], dict[str, Any]] = {}
    for row in rows:
        k = tuple(row[f] for f in key_fields)
        prev = latest.get(k)
        if prev is None:
            latest[k] = row
        else:
            prev_date = prev.get("effective_on") or prev.get("reported_on", "")
            curr_date = row.get("effective_on") or row.get("reported_on", "")
            if curr_date > prev_date:
                latest[k] = row
            elif curr_date == prev_date:
                prev_id = prev.get("limit_id") or prev.get("report_id") or ""
                curr_id = row.get("limit_id") or row.get("report_id") or ""
                if curr_id > prev_id:
                    latest[k] = row
    return latest


def evaluate_case_metrics(req: MarketingRequest, raw: dict[str, Any]) -> dict[str, Any]:
    """Deterministically compute all primary/secondary metrics, caps, A/B arms, and video segments."""
    scopes_by_id = {s["scope_id"]: s for s in raw["scopes"]}
    ads_by_id = {a["ad_id"]: a for a in raw["ads"]}

    # Latest outcome report per (delivery_id, event)
    latest_outcomes = resolve_latest_reports(raw["outcome_reports"], ("delivery_id", "event"))
    # Latest secondary report per (delivery_id, metric)
    latest_secondaries = resolve_latest_reports(raw["secondary_reports"], ("delivery_id", "metric"))
    # Latest active ad limit per (scope_id, ad_id)
    latest_limits = resolve_latest_reports(raw["ad_limits"], ("scope_id", "ad_id"))

    limits_by_pair: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    for lim in raw["ad_limits"]:
        limits_by_pair[(lim["scope_id"], lim["ad_id"])].append(lim)

    # Group deliveries by (ad_id, scope_id) preserving order
    dels_by_pair: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    for d in raw["deliveries"]:
        if d["scope_id"] in scopes_by_id:
            dels_by_pair[(d["ad_id"], d["scope_id"])].append(d)

    evaluations: list[AdScopeEvaluation] = []
    decision_metrics: list[DecisionMetricItem] = []

    for (ad_id, scope_id), dels in dels_by_pair.items():
        scope = scopes_by_id[scope_id]
        spend_usd = round(sum(float(d["spend_usd"]) for d in dels), 2)

        # Pool outcome counts across deliveries in the same (ad_id, scope_id) if multiple exist
        # (unless distinct deliveries represent separate reports, check individual or summed)
        out_reports: list[dict[str, Any]] = []
        funnel_reports: list[dict[str, Any]] = []
        sec_reports: list[dict[str, Any]] = []
        for d in dels:
            did = d["delivery_id"]
            if (did, req.success_event) in latest_outcomes:
                out_reports.append(latest_outcomes[(did, req.success_event)])
            for (d_k, ev_k), r_val in latest_outcomes.items():
                if d_k == did and r_val["stage"] == "funnel":
                    funnel_reports.append(r_val)
            if (did, req.secondary_metric) in latest_secondaries:
                sec_reports.append(latest_secondaries[(did, req.secondary_metric)])

        active_limit = latest_limits.get((scope_id, ad_id))
        all_lims = limits_by_pair.get((scope_id, ad_id), [])

        # Determine outcome count & status
        if not out_reports:
            qualifying_outcomes = None
            outcome_status = "unavailable"
            latest_out = None
        elif any(r["count"] is None for r in out_reports):
            qualifying_outcomes = None
            outcome_status = "pending"
            latest_out = out_reports[-1]
        else:
            qualifying_outcomes = sum(int(r["count"]) for r in out_reports)
            outcome_status = "confirmed"
            latest_out = out_reports[-1]

        # Determine secondary metric & status
        if not sec_reports:
            sec_status = "unavailable"
            sec_val = None
            meets_limit = None
            num = None
            den = None
            latest_sec = None
        elif any(r["numerator"] is None for r in sec_reports):
            sec_status = "pending"
            sec_val = None
            meets_limit = None
            num = None
            den = sec_reports[-1]["denominator"]
            latest_sec = sec_reports[-1]
        else:
            num = sum(int(r["numerator"]) for r in sec_reports)
            den = sum(int(r["denominator"]) for r in sec_reports)
            latest_sec = sec_reports[-1]
            if den <= 0:
                sec_status = "unavailable"
                sec_val = None
                meets_limit = None
            else:
                sec_status = "confirmed"
                raw_pct = 100.0 * num / den
                sec_val = round(raw_pct, 2)
                if req.secondary_operator == "<=":
                    meets_limit = raw_pct <= req.secondary_limit_pct + 1e-12
                else:
                    meets_limit = raw_pct >= req.secondary_limit_pct - 1e-12

        # Compute primary metric
        unit_contrib: float | None = None
        if req.objective == "cost_per_outcome":
            primary_unit = "USD"
            if outcome_status != "confirmed" or qualifying_outcomes is None:
                primary_val = None
                primary_status = outcome_status
            elif qualifying_outcomes == 0:
                primary_val = None
                primary_status = "unavailable"
            else:
                primary_val = round(spend_usd / qualifying_outcomes, 2)
                primary_status = "confirmed"
            nv_per_dollar = None
        elif req.objective == "max_confirmed_outcomes":
            primary_unit = "count"
            primary_val = qualifying_outcomes
            primary_status = outcome_status
            nv_per_dollar = round(qualifying_outcomes / spend_usd, 4) if (qualifying_outcomes is not None and spend_usd > 0) else None
        elif req.objective == "net_value":
            primary_unit = "USD"
            base_val = req.outcome_value_usd
            if base_val is None and active_limit:
                base_val = _extract_signed_contribution_from_text(active_limit["reason"], ad_id)
            if base_val is None:
                base_val = _extract_signed_contribution_from_text(req.question, ad_id)
            inc = req.incentive_cost_usd or 0.0
            if base_val is not None:
                unit_contrib = round(base_val - inc, 4)
            if outcome_status != "confirmed" or qualifying_outcomes is None or unit_contrib is None:
                primary_val = None
                primary_status = outcome_status if unit_contrib is not None else "unavailable"
                nv_per_dollar = None
            else:
                primary_val = round(qualifying_outcomes * unit_contrib - spend_usd, 2)
                primary_status = "confirmed"
                nv_per_dollar = round(primary_val / spend_usd, 4) if spend_usd > 0 else None
        else:
            primary_unit = "USD"
            primary_val = None
            primary_status = "unavailable"
            nv_per_dollar = None

        # Effective ad-level spend cap inside this scope
        eff_cap: float | None = float(scope["max_spend_usd"]) if scope["max_spend_usd"] is not None else None
        if active_limit is not None:
            if active_limit["remaining_capacity"] == 0:
                eff_cap = 0.0
            elif active_limit["max_spend_usd"] is not None:
                lim_cap = float(active_limit["max_spend_usd"])
                eff_cap = lim_cap if eff_cap is None else min(eff_cap, lim_cap)

        ev = AdScopeEvaluation(
            ad_id=ad_id,
            scope_id=scope_id,
            scope=scope,
            deliveries=dels,
            spend_usd=spend_usd,
            qualifying_outcomes=qualifying_outcomes,
            outcome_status=outcome_status,
            latest_outcome_report=latest_out,
            funnel_reports=funnel_reports,
            latest_secondary_report=latest_sec,
            primary_value=primary_val,
            primary_status=primary_status,
            primary_unit=primary_unit,
            net_value_per_dollar=nv_per_dollar,
            unit_contribution_usd=unit_contrib,
            secondary_value=sec_val,
            secondary_status=sec_status,
            meets_limit=meets_limit,
            numerator=num,
            denominator=den,
            active_ad_limit=active_limit,
            effective_ad_cap_usd=eff_cap,
            all_ad_limits=all_lims,
        )
        evaluations.append(ev)

        if int(scope["eligible"]) == 1:
            decision_metrics.append(
                DecisionMetricItem(
                    ad_variant_id=ad_id,
                    scope=ScopeRef(scope_id=scope_id),
                    spend_usd=spend_usd,
                    qualifying_outcomes=qualifying_outcomes,
                    primary=PrimaryMetric(
                        name=req.objective,
                        value=primary_val,
                        unit=primary_unit,
                        status=primary_status,
                    ),
                    secondary=SecondaryMetric(
                        name=req.secondary_metric,
                        value=sec_val,
                        unit="percent",
                        status=sec_status,
                        operator=req.secondary_operator,
                        limit=req.secondary_limit_pct,
                        meets_limit=meets_limit,
                        numerator=num,
                        denominator=den,
                    ),
                )
            )

    # Summarize A/B comparisons with per-arm pooled metrics
    ab_summaries = _summarize_ab_tests(req, raw, latest_outcomes, latest_secondaries)
    # Summarize video segment CTA rates
    video_summaries = _summarize_video_segments(raw)

    return {
        "evaluations": evaluations,
        "decision_metrics": decision_metrics,
        "ab_summaries": ab_summaries,
        "video_summaries": video_summaries,
        "ads_by_id": ads_by_id,
        "scopes_by_id": scopes_by_id,
    }


def _summarize_ab_tests(
    req: MarketingRequest,
    raw: dict[str, Any],
    latest_outcomes: dict[tuple[str, str], dict[str, Any]],
    latest_secondaries: dict[tuple[str, str], dict[str, Any]],
) -> list[dict[str, Any]]:
    del_by_id = {d["delivery_id"]: d for d in raw["deliveries"]}
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in raw["ab_tests"]:
        grouped[row["comparison_id"]].append(row)

    summaries: list[dict[str, Any]] = []
    for comp_id, rows in sorted(grouped.items()):
        arms: dict[str, list[dict[str, Any]]] = defaultdict(list)
        for r in rows:
            arms[r["arm_id"]].append(r)
        arm_details: dict[str, Any] = {}
        for arm_id, arm_rows in sorted(arms.items()):
            total_spend = 0.0
            total_out = 0
            out_pending = False
            sec_num = 0
            sec_den = 0
            sec_pending = False
            dids = []
            for ar in arm_rows:
                did = ar["delivery_id"]
                dids.append(did)
                d = del_by_id.get(did)
                if d:
                    total_spend += float(d["spend_usd"])
                orow = latest_outcomes.get((did, req.success_event))
                if orow is None or orow["count"] is None:
                    out_pending = True
                else:
                    total_out += int(orow["count"])
                srow = latest_secondaries.get((did, req.secondary_metric))
                if srow is None or srow["numerator"] is None:
                    sec_pending = True
                else:
                    sec_num += int(srow["numerator"])
                    sec_den += int(srow["denominator"])
            cpo = round(total_spend / total_out, 2) if (not out_pending and total_out > 0) else None
            sec_rate = round(100.0 * sec_num / sec_den, 2) if (not sec_pending and sec_den > 0) else None
            arm_details[arm_id] = {
                "delivery_ids": dids,
                "spend_usd": round(total_spend, 2),
                "qualifying_outcomes": None if out_pending else total_out,
                "cost_per_outcome": cpo,
                "secondary_numerator": None if sec_pending else sec_num,
                "secondary_denominator": sec_den if sec_den else None,
                "secondary_rate_pct": sec_rate,
                "assignment_method": arm_rows[0]["assignment_method"],
                "changed_element": arm_rows[0]["changed_element"],
                "held_fixed": arm_rows[0]["held_fixed"],
                "reported_on": arm_rows[0]["reported_on"],
            }
        summaries.append({"comparison_id": comp_id, "arms": arm_details})
    return summaries


def _summarize_video_segments(raw: dict[str, Any]) -> list[dict[str, Any]]:
    del_by_id = {d["delivery_id"]: d for d in raw["deliveries"]}
    out: list[dict[str, Any]] = []
    for seg in raw["video_segment_metrics"]:
        starts = int(seg["playbacks_at_start"])
        clicks = seg["cta_clicks"]
        ctr_per_100 = round(100.0 * int(clicks) / starts, 2) if (clicks is not None and starts > 0) else None
        d = del_by_id.get(seg["delivery_id"], {})
        out.append({
            **seg,
            "ad_id": d.get("ad_id"),
            "scope_id": d.get("scope_id"),
            "start_sec": round(int(seg["segment_start_ms"]) / 1000.0, 2),
            "end_sec": round(int(seg["segment_end_ms"]) / 1000.0, 2),
            "cta_clicks_per_100_starts": ctr_per_100,
        })
    return out
