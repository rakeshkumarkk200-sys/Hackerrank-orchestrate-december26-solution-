from __future__ import annotations

import argparse
import csv
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from src.agent import MarketingAgent
from src.config import get_settings
from src.db import DatasetStore
from src.llm_client import OpenRouterClient, UsageLedger
from src.media_inspector import MediaInspector
from src.trace_logger import TraceLogger

OUTPUT_COLUMNS = [
    "case_id",
    "allocations_json",
    "unallocated_budget_usd",
    "decision_metrics_json",
    "creative_recommendations_json",
    "comparisons_json",
    "evidence_refs_json",
    "rationale",
]


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Run HackerRank Orchestrate December 2026 marketing campaign agent.")
    p.add_argument("--input", default="marketing_requests.csv", help="Input CSV inside dataset/ (default: marketing_requests.csv)")
    p.add_argument("--output", default="", help="Output CSV path (default: <repo_root>/output.csv)")
    p.add_argument("--limit", type=int, default=None, help="Process only first N requests")
    p.add_argument("--batch-size", type=int, default=1, help="Cases per OpenRouter call (use 10-12 to fit free-tier RPD limits)")
    p.add_argument("--force", action="store_true", help="Ignore cached per-case LLM outputs")
    p.add_argument("--skip-media", action="store_true", help="Skip indexing uncached media files")
    p.add_argument("--deterministic-only", action="store_true", help="Run without calling OpenRouter (dry-run / offline tests)")
    p.add_argument("--fallback-on-429", action="store_true", help="Use cached LLM plans + deterministic neuro-symbolic fallback if daily API quota is exhausted")
    p.add_argument("--concurrency", type=int, default=None, help="Worker thread concurrency")
    p.add_argument("--run-eval", action="store_true", help="Run evaluation/main.py after generating output CSV")
    return p.parse_args()


def main() -> int:
    args = parse_args()
    output_path = Path(args.output) if args.output else None
    settings = get_settings(output_csv_path=output_path)
    concurrency = args.concurrency or settings.max_concurrency

    store = DatasetStore(settings.dataset_dir)
    ledger_path = settings.evaluation_dir / "usage_ledger.json"
    ledger = UsageLedger() if args.force else UsageLedger.load(ledger_path)
    client: OpenRouterClient | None = None
    if not args.deterministic_only:
        client = OpenRouterClient(settings, ledger=ledger)

    media_inspector = MediaInspector(settings, client=client)
    if not args.skip_media and not args.deterministic_only:
        print("[1/3] Indexing creative media assets (cached in code/cache/media_cache.json)...", flush=True)
        media_inspector.ensure_all_indexed()

    reqs = store.load_requests(args.input)
    if args.limit is not None:
        reqs = reqs[: args.limit]

    trace_logger = TraceLogger(settings.traces_dir)
    agent = MarketingAgent(settings, store, media_inspector, client, trace_logger)

    print(
        f"[2/3] Solving {len(reqs)} requests from {args.input} "
        f"(batch_size={args.batch_size}, concurrency={concurrency})...",
        flush=True,
    )
    results_by_id: dict[str, dict[str, str]] = {}

    if args.batch_size > 1 and not args.deterministic_only:
        cached_reqs = []
        uncached_reqs = []
        for req in reqs:
            if not args.force and (agent.case_cache_dir / f"{req.case_id}.json").exists():
                cached_reqs.append(req)
            else:
                uncached_reqs.append(req)

        if cached_reqs:
            for c_req in cached_reqs:
                results_by_id[c_req.case_id] = agent.solve_case(c_req, force=False, deterministic_only=False)
            print(f"  Loaded {len(cached_reqs)}/{len(reqs)} cached cases; {len(uncached_reqs)} remaining.", flush=True)

        batches = [uncached_reqs[i : i + args.batch_size] for i in range(0, len(uncached_reqs), args.batch_size)]
        quota_exhausted = False
        with ThreadPoolExecutor(max_workers=max(1, concurrency)) as pool:
            futs = {pool.submit(agent.solve_batch, b, force=args.force): b for b in batches}
            done = len(cached_reqs)
            for fut in as_completed(futs):
                batch_reqs = futs[fut]
                try:
                    batch_map = fut.result()
                except Exception as exc:
                    if args.fallback_on_429 and ("free-models-per-day" in str(exc) or "RateLimitError" in type(exc).__name__):
                        if not quota_exhausted:
                            print("  [Notice] OpenRouter daily quota exhausted; completing uncached batch via deterministic neuro-symbolic fallback.", flush=True)
                            quota_exhausted = True
                        batch_map = {
                            r.case_id: agent.solve_case(r, force=args.force, deterministic_only=True)
                            for r in batch_reqs
                        }
                    else:
                        raise
                results_by_id.update(batch_map)
                ledger.save(ledger_path)
                done += len(batch_map)
                print(f"  Completed {done}/{len(reqs)}", flush=True)
    elif concurrency <= 1 or len(reqs) <= 1:
        for idx, req in enumerate(reqs, 1):
            results_by_id[req.case_id] = agent.solve_case(
                req, force=args.force, deterministic_only=args.deterministic_only
            )
            if idx % 25 == 0 or idx == len(reqs):
                print(f"  Completed {idx}/{len(reqs)}", flush=True)
    else:
        with ThreadPoolExecutor(max_workers=concurrency) as pool:
            futs = {
                pool.submit(
                    agent.solve_case,
                    req,
                    force=args.force,
                    deterministic_only=args.deterministic_only,
                ): req.case_id
                for req in reqs
            }
            done = 0
            for fut in as_completed(futs):
                cid = futs[fut]
                results_by_id[cid] = fut.result()
                done += 1
                if done % 25 == 0 or done == len(reqs):
                    print(f"  Completed {done}/{len(reqs)}", flush=True)

    settings.output_csv_path.parent.mkdir(parents=True, exist_ok=True)
    with settings.output_csv_path.open("w", encoding="utf-8", newline="\n") as f:
        writer = csv.DictWriter(f, fieldnames=OUTPUT_COLUMNS, lineterminator="\n")
        writer.writeheader()
        for req in reqs:
            writer.writerow(results_by_id[req.case_id])

    ledger.save(ledger_path)
    summary = ledger.summarize()
    print(
        f"[3/3] Wrote {len(reqs)} rows to {settings.output_csv_path}. "
        f"Calls={summary['total_calls']}, Tokens={summary['total_tokens']}, EstCost=${summary['total_cost_usd']:.6f}",
        flush=True,
    )
    store.close()

    if args.run_eval:
        from evaluation.main import run_evaluation

        run_evaluation(
            input_csv=args.input,
            output_csv=settings.output_csv_path,
            deterministic_only=args.deterministic_only,
            limit=args.limit,
        )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
