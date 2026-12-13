from __future__ import annotations

import sys
import unittest
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
CODE_DIR = TESTS_DIR.parent
if str(TESTS_DIR) not in sys.path:
    sys.path.insert(0, str(TESTS_DIR))
if str(CODE_DIR) not in sys.path:
    sys.path.insert(0, str(CODE_DIR))

import test_deterministic
import test_output_contract


class OrchestrateTests(unittest.TestCase):
    def test_sample_37_alignment(self) -> None:
        test_deterministic.test_sample_37_deterministic_alignment()

    def test_as_of_cutoff(self) -> None:
        test_deterministic.test_as_of_cutoff_excludes_future_limits_and_reports()

    def test_snapshot_and_indivisible_block(self) -> None:
        test_deterministic.test_snapshot_replacement_and_indivisible_block()

    def test_sample_output_contract(self) -> None:
        test_output_contract.test_sample_output_template_validates()

    def test_generated_output_csv_if_present(self) -> None:
        out_csv = CODE_DIR.parent / "output.csv"
        if out_csv.exists():
            test_output_contract.validate_csv_contract(out_csv, expected_count=500, check_lf=True)


if __name__ == "__main__":
    unittest.main(verbosity=2)
