"""Checks for a proposed priority that depends on one uncertain effort estimate."""

import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "skills/venturemorph/scripts/compare_effort.py"
SPEC = importlib.util.spec_from_file_location("compare_effort", SCRIPT)
effort = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(effort)


class EffortTests(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, "-I", "-B", str(SCRIPT), *args],
            capture_output=True, text=True, timeout=15,
        )

    def test_an_optimistic_lead_reverses(self):
        result = self.run_cli("--same-basis", "--a-outcomes", "120", "--a-hours", "6", "10",
                              "--b-outcomes", "90", "--b-hours", "6")
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report["comparison"], "reverses")
        self.assertEqual(report["tie_at_a_hours"], "8")
        self.assertEqual(report["b_per_hour"], "15")
        self.assertEqual(report["endpoints"], [
            {"a_hours": "6", "a_per_hour": "20", "lead": "A"},
            {"a_hours": "10", "a_per_hour": "12", "lead": "B"},
        ])

    def test_boundary_ties_are_not_reversals(self):
        for low, high, outcome in ((5, 7, "A"), (6, 8, "A_or_tie"), (8, 8, "tie"),
                                   (8, 10, "B_or_tie"), (9, 11, "B")):
            with self.subTest(low=low, high=high):
                report = effort.compare_effort(120, low, high, 90, 6)
                self.assertEqual(report["comparison"], outcome)
                self.assertEqual(report["tie_at_a_hours"], "8" if low <= 8 <= high else None)

    def test_exact_comparison_near_a_fractional_threshold(self):
        report = effort.compare_effort(1, "0.333333", "0.333334", 3, 1)
        self.assertEqual(report["tie_at_a_hours"], "1/3")
        self.assertEqual(report["comparison"], "reverses")
        # Both rates would round to 1.00 even though A leads throughout.
        self.assertEqual(effort.compare_effort(1001, 1000, "1000.99", 1, 1)["comparison"], "A")

    def test_zero_counts_are_known_outcomes(self):
        for a, b, comparison in ((0, 5, "B"), (5, 0, "A"), (0, 0, "tie")):
            report = effort.compare_effort(a, 1, 5, b, 2)
            self.assertEqual(report["comparison"], comparison)
            self.assertIsNone(report["tie_at_a_hours"])

    def test_scaling_both_counts_or_all_hours_preserves_the_order(self):
        for scale in (1, 7, 1000):
            for factor in (1, 9):
                report = effort.compare_effort(120 * scale, 6 * factor, 10 * factor,
                                              90 * scale, 6 * factor)
                self.assertEqual(report["comparison"], "reverses")
                self.assertEqual(report["tie_at_a_hours"], str(8 * factor))

    def test_invalid_numbers_and_ranges(self):
        for value in (0, -1, True, "0.0000001", "NaN", "inf", "1e5", "1/2", "", "3,5", 10**13):
            with self.subTest(value=value), self.assertRaises(ValueError):
                effort.compare_effort(1, 1, 2, 3, value)
        for value in (True, -1, "1.2", "?", 10**13):
            with self.subTest(value=value), self.assertRaises(ValueError):
                effort.compare_effort(value, 1, 2, 3, 4)
        with self.assertRaises(ValueError):
            effort.compare_effort(1, 7, 6, 1, 1)

    def test_missing_confirmation_or_unknown_effort_produces_no_result(self):
        valid = ["--a-outcomes", "120", "--a-hours", "6", "10", "--b-outcomes", "90", "--b-hours", "6"]
        for args in (valid, ["--same-basis", *valid[:-1], "unknown"]):
            result = self.run_cli(*args)
            self.assertEqual(result.returncode, 2)
            self.assertEqual(result.stdout, "")
            self.assertNotIn("Traceback", result.stderr)
