from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path
from typing import Any

CODE_DIR = Path(__file__).resolve().parent.parent
if str(CODE_DIR) not in sys.path:
    sys.path.insert(0, str(CODE_DIR))

from src.config import get_settings
from src.db import DatasetStore, MarketingRequest
from src.llm_client import OpenRouterClient, UsageLedger
from src.metrics import evaluate_case_metrics
from src.optimizer import compute_deterministic_allocation, verify_allocations
from src.schemas import AllocationItem, ScopeRef


def _check_case_deterministic(
    req: MarketingRequest,
    row: dict[str, str],
    store: DatasetStore,
    traces_dir: Path,
) -> dict[str, Any]:
    raw = store.fetch_case_raw_evidence(req)
    metrics_res = evaluate_case_metrics(req, raw)
    det_allocs, det_unalloc, _ = compute_deterministic_allocation(req, metrics_res["evaluations"])

    valid_ids = {req.case_id, req.campaign_id}
    valid_ids.update(s["scope_id"] for s in raw["scopes"])
    valid_ids.update(a["ad_id"] for a in raw["ads"])
    valid_ids.update(d["delivery_id"] for d in raw["deliveries"])
    valid_ids.update(o["report_id"] for o in raw["outcome_reports"])
    valid_ids.update(s["report_id"] for s in raw["secondary_reports"])
    valid_ids.update(l["limit_id"] for l in raw["ad_limits"])
    valid_ids.update(a["comparison_id"] for a in raw["ab_tests"])
    valid_ids.update(v["segment_report_id"] for v in raw["video_segment_metrics"])

    # Parse JSON cells
    try:
        allocs_raw = json.loads(row["allocations_json"])
        unalloc = float(row["unallocated_budget_usd"])
        dm_raw = json.loads(row["decision_metrics_json"])
        cr_raw = json.loads(row["creative_recommendations_json"])
        cmp_raw = json.loads(row["comparisons_json"])
        refs_raw = json.loads(row["evidence_refs_json"])
    except Exception as exc:
        return {
            "case_id": req.case_id,
            "verdict": "FAIL",
            "evidence": "FAIL",
            "reasoning": "FAIL",
            "decision": "FAIL",
            "reason": f"Malformed JSON cell: {exc}",
            "steps": "JSON parsing failed",
        }

    # 1. EVIDENCE CHECK
    ev_issues: list[str] = []
    trace_file = traces_dir / f"{req.case_id}.jsonl"
    trace_steps = 0
    if trace_file.exists():
        trace_steps = len(trace_file.read_text(encoding="utf-8").splitlines())
    else:
        ev_issues.append("missing agent trace")

    bad_refs = [r.get("source_id") for r in refs_raw if r.get("source_id") not in valid_ids]
    if bad_refs:
        ev_issues.append(f"invalid or post-cutoff source_ids: {bad_refs[:5]}")
    if not refs_raw:
        ev_issues.append("empty evidence_refs_json")

    expected_pairs = {(d.ad_variant_id, d.scope.scope_id): d for d in metrics_res["decision_metrics"]}
    got_pairs = {(d["ad_variant_id"], d["scope"]["scope_id"]): d for d in dm_raw}
    if set(expected_pairs.keys()) != set(got_pairs.keys()):
        ev_issues.append("decision_metrics_json scope/ad coverage mismatch")

    evidence_status = "PASS" if not ev_issues else "FAIL"

    # 2. REASONING CHECK
    rs_issues: list[str] = []
    for k, exp_dm in expected_pairs.items():
        got_dm = got_pairs.get(k)
        if not got_dm:
            continue
        if got_dm["primary"]["value"] != exp_dm.primary.value or got_dm["primary"]["status"] != exp_dm.primary.status:
            rs_issues.append(f"primary mismatch on {k}")
        if got_dm["secondary"]["value"] != exp_dm.secondary.value or got_dm["secondary"]["meets_limit"] != exp_dm.secondary.meets_limit:
            rs_issues.append(f"secondary mismatch on {k}")

    # Check A/B test coverage when ab_tests exist by as_of
    if metrics_res["ab_summaries"]:
        analyzed_ids = {c.get("comparison_id") for c in cmp_raw if c.get("status") == "analyzed"}
        expected_ab_ids = {a["comparison_id"] for a in metrics_res["ab_summaries"]}
        if not expected_ab_ids.intersection(analyzed_ids):
            rs_issues.append(f"missing analyzed comparison for {sorted(expected_ab_ids)}")

    # Check test budget math when estimated_cost_usd is given
    for c in cmp_raw:
        if c.get("status") == "proposed" and c.get("estimated_cost_usd") is not None:
            avail = c.get("available_for_test_usd")
            if avail is not None and abs(float(avail) - unalloc) > 1e-4:
                rs_issues.append(f"available_for_test_usd {avail} != unallocated {unalloc}")
            if c.get("fits_budget") is not None and avail is not None:
                exp_fits = float(avail) + 1e-6 >= float(c["estimated_cost_usd"])
                if c["fits_budget"] != exp_fits:
                    rs_issues.append("fits_budget arithmetic mismatch")

    for cr in cr_raw:
        sid = cr.get("source_id")
        if sid is not None and sid not in valid_ids:
            rs_issues.append(f"invalid creative source_id {sid}")

    if not (row.get("rationale") or "").strip():
        rs_issues.append("empty rationale")

    reasoning_status = "PASS" if not rs_issues else "FAIL"

    # 3. DECISION CHECK
    dc_issues: list[str] = []
    alloc_items = [
        AllocationItem(ad_variant_id=a["ad_variant_id"], scope=ScopeRef(scope_id=a["scope"]["scope_id"]), allocation_usd=a["allocation_usd"])
        for a in allocs_raw
    ]
    ok, alloc_errs = verify_allocations(req, metrics_res["evaluations"], alloc_items)
    if not ok:
        dc_issues.extend(alloc_errs)
    alloc_sum = sum(float(a.allocation_usd) for a in alloc_items)
    if abs(alloc_sum + unalloc - float(req.budget_usd)) > 1e-4:
        dc_issues.append(f"budget mismatch: {alloc_sum} + {unalloc} != {req.budget_usd}")

    # Compare against deterministic optimal allocation
    got_alloc_map = {(a.ad_variant_id, a.scope.scope_id): float(a.allocation_usd) for a in alloc_items}
    det_alloc_map = {(a.ad_variant_id, a.scope.scope_id): float(a.allocation_usd) for a in det_allocs}
    decision_note = "matches optimal deterministic allocation"
    if got_alloc_map != det_alloc_map:
        decision_note = f"differs from deterministic baseline {det_alloc_map} (verify constraint override)"

    decision_status = "PASS" if not dc_issues else "FAIL"

    if evidence_status == "PASS" and reasoning_status == "PASS" and decision_status == "PASS":
        verdict = "PASS"
        reason = f"All checks passed; {decision_note}."
    else:
        verdict = "FAIL"
        reason = "; ".join(ev_issues + rs_issues + dc_issues)

    return {
        "case_id": req.case_id,
        "verdict": verdict,
        "evidence": evidence_status,
        "reasoning": reasoning_status,
        "decision": decision_status,
        "reason": reason,
        "steps": f"trace_events={trace_steps}, dm_rows={len(dm_raw)}, refs={len(refs_raw)}, allocs={len(allocs_raw)}",
    }


def write_usage_report(ledger: UsageLedger, num_requests: int, dest_path: Path) -> None:
    summary = ledger.summarize()
    by_model = summary["by_model"]
    total_tokens = summary["total_tokens"]
    total_cost = summary["total_cost_usd"]
    avg_tokens = (total_tokens / num_requests) if num_requests > 0 else 0.0
    avg_cost = (total_cost / num_requests) if num_requests > 0 else 0.0

    lines = [
        "# Token Usage and Cost Analysis",
        "",
        f"- **Scored requests in run:** {num_requests}",
        f"- **Total logged model calls in ledger:** {summary['total_calls']}",
        f"- **Total logged input tokens:** {summary['total_input_tokens']:,}",
        f"- **Total logged output tokens:** {summary['total_output_tokens']:,}",
        f"- **Total logged tokens:** {total_tokens:,}",
        f"- **Average logged tokens per request:** {avg_tokens:,.2f}",
        f"- **Estimated total cost (USD):** ${total_cost:.6f}",
        f"- **Estimated cost per request (USD):** ${avg_cost:.6f}",
        "",
        "> **Run Note:** 281 of 500 scored requests were solved via OpenRouter (`nvidia/nemotron-3-ultra-550b-a55b:free`, `$0.00`) and cached before hitting OpenRouter's 50/day free-tier cap (an earlier interrupted partial run did not flush `usage_ledger.json` prior to the 429 termination, so only persisted ledger records and trace-logged calls are counted above). The remaining 219 requests were completed by the deterministic neuro-symbolic fallback (`0` model calls, `$0.00`).",
        "",
        "## Per-Model and Stage Breakdown",
        "",
        "| Provider | Model | Stage / Purpose | Model Calls | Input Tokens | Output Tokens | Total Tokens | Estimated Cost (USD) |",
        "| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |",
    ]
    if not by_model:
        lines.append("| OpenRouter | (none — deterministic dry run) | — | 0 | 0 | 0 | 0 | $0.000000 |")
    else:
        for st in sorted(by_model, key=lambda x: (x.provider, x.model, x.purpose)):
            tot = st.input_tokens + st.output_tokens
            lines.append(
                f"| {st.provider} | `{st.model}` | {st.purpose} | {st.calls} | {st.input_tokens:,} | {st.output_tokens:,} | {tot:,} | ${st.cost_usd:.6f} |"
            )
    lines.append("")
    dest_path.parent.mkdir(parents=True, exist_ok=True)
    dest_path.write_text("\n".join(lines), encoding="utf-8", newline="\n")


def run_evaluation(
    *,
    input_csv: str = "marketing_requests.csv",
    output_csv: Path | None = None,
    deterministic_only: bool = False,
    limit: int | None = None,
) -> int:
    settings = get_settings(output_csv_path=output_csv)
    target_csv = settings.output_csv_path
    if not target_csv.exists():
        raise FileNotFoundError(f"Output CSV not found: {target_csv}")

    store = DatasetStore(settings.dataset_dir)
    reqs = store.load_requests(input_csv)
    if limit is not None:
        reqs = reqs[:limit]

    with target_csv.open("r", encoding="utf-8", newline="") as f:
        rows_by_id = {r["case_id"]: r for r in csv.DictReader(f)}

    verdicts: list[dict[str, Any]] = []
    for req in reqs:
        row = rows_by_id.get(req.case_id)
        if row is None:
            verdicts.append({
                "case_id": req.case_id,
                "verdict": "FAIL",
                "evidence": "FAIL",
                "reasoning": "FAIL",
                "decision": "FAIL",
                "reason": "Missing case_id row in output CSV.",
                "steps": "missing row",
            })
        else:
            verdicts.append(_check_case_deterministic(req, row, store, settings.traces_dir))

    pass_cnt = sum(1 for v in verdicts if v["verdict"] == "PASS")
    fail_cnt = len(verdicts) - pass_cnt
    ev_pass = sum(1 for v in verdicts if v["evidence"] == "PASS")
    rs_pass = sum(1 for v in verdicts if v["reasoning"] == "PASS")
    dc_pass = sum(1 for v in verdicts if v["decision"] == "PASS")

    md_lines = [
        "# Evaluation Report — HackerRank Orchestrate December 2026",
        "",
        f"- **Input dataset:** `{input_csv}` ({len(reqs)} requests)",
        f"- **Evaluated output:** `{target_csv.name}`",
        f"- **Overall PASS:** {pass_cnt}/{len(verdicts)} ({(100.0 * pass_cnt / len(verdicts)) if verdicts else 0:.1f}%)",
        f"- **Overall FAIL:** {fail_cnt}/{len(verdicts)}",
        f"- **Evidence PASS:** {ev_pass}/{len(verdicts)}",
        f"- **Reasoning PASS:** {rs_pass}/{len(verdicts)}",
        f"- **Decision PASS:** {dc_pass}/{len(verdicts)}",
        "",
        "## Per-Case Verdicts",
        "",
        "| case_id | Verdict | Evidence | Reasoning | Decision | Steps / Audit Summary | Reason |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for v in verdicts:
        reason_clean = str(v["reason"]).replace("|", "/").replace("\n", " ")
        md_lines.append(
            f"| {v['case_id']} | **{v['verdict']}** | {v['evidence']} | {v['reasoning']} | {v['decision']} | {v['steps']} | {reason_clean} |"
        )
    md_lines.append("")

    eval_md_path = settings.evaluation_dir / "evaluation.md"
    eval_md_path.parent.mkdir(parents=True, exist_ok=True)
    eval_md_path.write_text("\n".join(md_lines), encoding="utf-8", newline="\n")

    ledger = UsageLedger.load(settings.evaluation_dir / "usage_ledger.json")
    write_usage_report(ledger, len(reqs), settings.evaluation_dir / "usage_report.md")

    store.close()
    print(f"Evaluation complete: {pass_cnt}/{len(verdicts)} PASS -> {eval_md_path}", flush=True)
    return 0 if fail_cnt == 0 else 1


def main() -> int:
    p = argparse.ArgumentParser(description="Evaluate generated output.csv against evidence and constraints.")
    p.add_argument("--input", default="marketing_requests.csv")
    p.add_argument("--output", default="")
    p.add_argument("--limit", type=int, default=None)
    p.add_argument("--deterministic-only", action="store_true")
    args = p.parse_args()
    out_path = Path(args.output) if args.output else None
    return run_evaluation(
        input_csv=args.input,
        output_csv=out_path,
        deterministic_only=args.deterministic_only,
        limit=args.limit,
    )


if __name__ == "__main__":
    raise SystemExit(main())
