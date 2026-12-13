from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

CODE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(CODE_DIR))

from src.config import get_settings
from src.db import DatasetStore
from src.metrics import evaluate_case_metrics
from src.optimizer import compute_deterministic_allocation, verify_allocations


def test_sample_37_deterministic_alignment() -> None:
    settings = get_settings()
    store = DatasetStore(settings.dataset_dir)
    try:
        reqs = store.load_requests("sample_marketing_requests.csv")
        with (settings.dataset_dir / "sample_output.csv").open("r", encoding="utf-8") as f:
            expected = {r["case_id"]: r for r in csv.DictReader(f)}

        assert len(reqs) == 37
        for req in reqs:
            raw = store.fetch_case_raw_evidence(req)
            res = evaluate_case_metrics(req, raw)
            allocs, unalloc, _ = compute_deterministic_allocation(req, res["evaluations"])
            exp = expected[req.case_id]

            got_alloc = {(a.ad_variant_id, a.scope.scope_id): float(a.allocation_usd) for a in allocs}
            exp_alloc = {
                (a["ad_variant_id"], a["scope"]["scope_id"]): float(a["allocation_usd"])
                for a in json.loads(exp["allocations_json"])
            }
            assert got_alloc == exp_alloc, f"{req.case_id} allocation mismatch: {got_alloc} != {exp_alloc}"
            assert abs(float(unalloc) - float(exp["unallocated_budget_usd"])) < 1e-6, f"{req.case_id} unallocated mismatch"

            ok, errs = verify_allocations(req, res["evaluations"], allocs)
            assert ok, f"{req.case_id} verifier failed: {errs}"

            got_dm = {
                (d.ad_variant_id, d.scope.scope_id): (
                    d.primary.value,
                    d.primary.status,
                    d.secondary.value,
                    d.secondary.status,
                    d.secondary.meets_limit,
                )
                for d in res["decision_metrics"]
            }
            exp_dm = {
                (d["ad_variant_id"], d["scope"]["scope_id"]): (
                    d["primary"]["value"],
                    d["primary"]["status"],
                    d["secondary"]["value"],
                    d["secondary"]["status"],
                    d["secondary"]["meets_limit"],
                )
                for d in json.loads(exp["decision_metrics_json"])
            }
            assert got_dm == exp_dm, f"{req.case_id} decision_metrics mismatch"
    finally:
        store.close()


def test_as_of_cutoff_excludes_future_limits_and_reports() -> None:
    settings = get_settings()
    store = DatasetStore(settings.dataset_dir)
    try:
        reqs = {r.case_id: r for r in store.load_requests("marketing_requests.csv")}
        req = reqs["case_50"]
        raw = store.fetch_case_raw_evidence(req)
        # ad-limit_11 is effective_on 2026-01-28, which is after as_of 2026-01-27
        limit_ids = {l["limit_id"] for l in raw["ad_limits"]}
        assert "ad-limit_10" in limit_ids
        assert "ad-limit_11" not in limit_ids
    finally:
        store.close()


def test_snapshot_replacement_and_indivisible_block() -> None:
    settings = get_settings()
    store = DatasetStore(settings.dataset_dir)
    try:
        reqs = {r.case_id: r for r in store.load_requests("marketing_requests.csv")}
        req = reqs["case_54"]
        raw = store.fetch_case_raw_evidence(req)
        res = evaluate_case_metrics(req, raw)
        allocs, unalloc, _ = compute_deterministic_allocation(req, res["evaluations"])
        # Latest outcome snapshot on delivery_825 (ad_41) is 108, not 228
        ev_41 = next(e for e in res["evaluations"] if e.ad_id == "ad_41" and e.scope_id == "scope_336")
        assert ev_41.qualifying_outcomes == 108
        assert len(allocs) == 1
        assert allocs[0].ad_variant_id == "ad_41"
        assert allocs[0].allocation_usd == 150
        assert unalloc == 10
    finally:
        store.close()
