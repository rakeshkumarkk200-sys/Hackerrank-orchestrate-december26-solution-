from __future__ import annotations

import csv
import glob
import os
import re
import sqlite3
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class MarketingRequest:
    case_id: str
    campaign_id: str
    question: str
    as_of: str
    decision_deadline: str
    budget_usd: float
    objective: str
    success_event: str
    outcome_value_usd: float | None
    incentive_cost_usd: float | None
    secondary_metric: str
    secondary_operator: str
    secondary_limit_pct: float


def _parse_opt_float(val: str) -> float | None:
    val = (val or "").strip()
    return float(val) if val else None


class DatasetStore:
    """Read-only repository for all campaign briefs, CSV requests, and SQLite evidence tables."""

    def __init__(self, dataset_dir: Path) -> None:
        self.dataset_dir = dataset_dir
        self.briefs = self._load_briefs()
        self._dbs: dict[str, sqlite3.Connection] = {}
        for name in [
            "case_scopes",
            "ads",
            "ad_limits",
            "delivery_report",
            "outcome_reports",
            "secondary_reports",
            "ab_tests",
            "video_segment_metrics",
        ]:
            path = (dataset_dir / f"{name}.sqlite").resolve()
            uri = f"file:{path.as_posix()}?mode=ro"
            conn = sqlite3.connect(uri, uri=True, check_same_thread=False)
            conn.row_factory = sqlite3.Row
            self._dbs[name] = conn

    def close(self) -> None:
        for conn in self._dbs.values():
            conn.close()

    def _load_briefs(self) -> dict[str, str]:
        briefs: dict[str, str] = {}
        for path in sorted(glob.glob(str(self.dataset_dir / "campaign_briefs" / "*.md"))):
            text = Path(path).read_text(encoding="utf-8")
            m = re.search(r"\*\*Campaign ID\*\*\s+`([^`]+)`", text)
            if m:
                briefs[m.group(1)] = text
        return briefs

    def load_requests(self, csv_filename: str = "marketing_requests.csv") -> list[MarketingRequest]:
        path = self.dataset_dir / csv_filename
        out: list[MarketingRequest] = []
        with path.open("r", encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                out.append(
                    MarketingRequest(
                        case_id=row["case_id"].strip(),
                        campaign_id=row["campaign_id"].strip(),
                        question=row["question"].strip(),
                        as_of=row["as_of"].strip(),
                        decision_deadline=row["decision_deadline"].strip(),
                        budget_usd=float(row["budget_usd"]),
                        objective=row["objective"].strip(),
                        success_event=row["success_event"].strip(),
                        outcome_value_usd=_parse_opt_float(row.get("outcome_value_usd", "")),
                        incentive_cost_usd=_parse_opt_float(row.get("incentive_cost_usd", "")),
                        secondary_metric=row["secondary_metric"].strip(),
                        secondary_operator=row["secondary_operator"].strip(),
                        secondary_limit_pct=float(row["secondary_limit_pct"]),
                    )
                )
        return out

    def _query(self, db_name: str, sql: str, params: tuple[Any, ...] = ()) -> list[dict[str, Any]]:
        cur = self._dbs[db_name].execute(sql, params)
        return [dict(r) for r in cur.fetchall()]

    def fetch_case_raw_evidence(self, req: MarketingRequest) -> dict[str, Any]:
        """Retrieve all records for a case strictly respecting the `as_of` cutoff."""
        as_of = req.as_of
        brief = self.briefs.get(req.campaign_id, "")
        scopes = self._query("case_scopes", "SELECT * FROM case_scopes WHERE case_id = ? ORDER BY scope_id", (req.case_id,))
        scope_ids = [s["scope_id"] for s in scopes]

        deliveries: list[dict[str, Any]] = []
        if scope_ids:
            ph = ",".join("?" * len(scope_ids))
            deliveries = self._query(
                "delivery_report",
                f"SELECT * FROM delivery_report WHERE scope_id IN ({ph}) AND delivery_date <= ? ORDER BY delivery_id",
                (*scope_ids, as_of),
            )

        # Include explicitly referenced delivery IDs from the question (e.g., reference extracts)
        explicit_dels = re.findall(r"\bdelivery_\d+\b", req.question)
        known_del_ids = {d["delivery_id"] for d in deliveries}
        extra_dels = [did for did in explicit_dels if did not in known_del_ids]
        if extra_dels:
            ph = ",".join("?" * len(extra_dels))
            deliveries.extend(
                self._query(
                    "delivery_report",
                    f"SELECT * FROM delivery_report WHERE delivery_id IN ({ph}) AND delivery_date <= ?",
                    (*extra_dels, as_of),
                )
            )

        del_ids = [d["delivery_id"] for d in deliveries]
        campaign_ads = self._query("ads", "SELECT * FROM ads WHERE campaign_id = ? ORDER BY ad_id", (req.campaign_id,))
        del_ad_ids = {d["ad_id"] for d in deliveries}
        known_ad_ids = {a["ad_id"] for a in campaign_ads}
        missing_ad_ids = sorted(del_ad_ids - known_ad_ids)
        if missing_ad_ids:
            ph = ",".join("?" * len(missing_ad_ids))
            campaign_ads.extend(self._query("ads", f"SELECT * FROM ads WHERE ad_id IN ({ph})", tuple(missing_ad_ids)))

        outcomes: list[dict[str, Any]] = []
        secondaries: list[dict[str, Any]] = []
        ab_tests: list[dict[str, Any]] = []
        video_segments: list[dict[str, Any]] = []
        if del_ids:
            dph = ",".join("?" * len(del_ids))
            outcomes = self._query(
                "outcome_reports",
                f"SELECT * FROM outcome_reports WHERE delivery_id IN ({dph}) AND reported_on <= ? ORDER BY reported_on, report_id",
                (*del_ids, as_of),
            )
            secondaries = self._query(
                "secondary_reports",
                f"SELECT * FROM secondary_reports WHERE delivery_id IN ({dph}) AND reported_on <= ? ORDER BY reported_on, report_id",
                (*del_ids, as_of),
            )
            ab_tests = self._query(
                "ab_tests",
                f"SELECT * FROM ab_tests WHERE delivery_id IN ({dph}) AND reported_on <= ? ORDER BY comparison_id, arm_id, delivery_id",
                (*del_ids, as_of),
            )
            # Pull sibling deliveries from the same A/B comparisons if reported by as_of
            comp_ids = sorted({a["comparison_id"] for a in ab_tests})
            if comp_ids:
                cph = ",".join("?" * len(comp_ids))
                ab_tests = self._query(
                    "ab_tests",
                    f"SELECT * FROM ab_tests WHERE comparison_id IN ({cph}) AND reported_on <= ? ORDER BY comparison_id, arm_id, delivery_id",
                    (*comp_ids, as_of),
                )
            video_segments = self._query(
                "video_segment_metrics",
                f"SELECT * FROM video_segment_metrics WHERE delivery_id IN ({dph}) AND reported_on <= ? ORDER BY delivery_id, segment_start_ms",
                (*del_ids, as_of),
            )

        ad_limits: list[dict[str, Any]] = []
        if scope_ids:
            sph = ",".join("?" * len(scope_ids))
            ad_limits = self._query(
                "ad_limits",
                f"SELECT * FROM ad_limits WHERE scope_id IN ({sph}) AND effective_on <= ? AND reported_on <= ? ORDER BY effective_on, reported_on, limit_id",
                (*scope_ids, as_of, as_of),
            )

        return {
            "brief": brief,
            "scopes": scopes,
            "ads": campaign_ads,
            "deliveries": deliveries,
            "outcome_reports": outcomes,
            "secondary_reports": secondaries,
            "ad_limits": ad_limits,
            "ab_tests": ab_tests,
            "video_segment_metrics": video_segments,
        }
