from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

CODE_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = CODE_DIR.parent
sys.path.insert(0, str(CODE_DIR))

from main import OUTPUT_COLUMNS


def validate_csv_contract(csv_path: Path, expected_count: int | None = None, check_lf: bool = True) -> None:
    raw_bytes = csv_path.read_bytes()
    if check_lf:
        assert b"\r\n" not in raw_bytes, f"{csv_path} must use LF line endings, not CRLF."
    text = raw_bytes.decode("utf-8")
    lines = text.splitlines()
    assert len(lines) >= 2

    with csv_path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == OUTPUT_COLUMNS, f"Header mismatch: {reader.fieldnames}"
        rows = list(reader)

    if expected_count is not None:
        assert len(rows) == expected_count, f"Expected {expected_count} rows, got {len(rows)}"

    json_cols = [
        "allocations_json",
        "decision_metrics_json",
        "creative_recommendations_json",
        "comparisons_json",
        "evidence_refs_json",
    ]
    for r in rows:
        assert r["case_id"], "Missing case_id"
        for col in json_cols:
            assert "\n" not in r[col], f"{r['case_id']} {col} must be single-line JSON"
            parsed = json.loads(r[col])
            assert isinstance(parsed, list), f"{r['case_id']} {col} must be a JSON array"
        assert r["rationale"].strip(), f"{r['case_id']} empty rationale"


def test_sample_output_template_validates() -> None:
    sample_out = REPO_ROOT / "dataset" / "sample_output.csv"
    validate_csv_contract(sample_out, expected_count=37, check_lf=False)
