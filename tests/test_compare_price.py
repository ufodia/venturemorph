"""Price changes where revenue recovery hides a contribution shortfall."""

import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "skills/venturemorph/scripts/compare_price.py"
SPEC = importlib.util.spec_from_file_location("compare_price", SCRIPT)
pricing = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(pricing)


class PriceTests(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, "-I", "-B", str(SCRIPT), *args],
            capture_output=True, text=True, timeout=15,
        )

    def test_guide_example_revenue_recovers_while_contribution_cannot(self):
        result = self.run_cli("--same-basis", "--current", "100", "20", "8",
                              "--proposed", "16", "8", "--capacity", "140")
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report["revenue"], dict(baseline=2000, proposed_per_unit=16,
                         minimum_units=125, status="within_capacity", delta_at_capacity=240))
        self.assertEqual(report["contribution"], dict(baseline=1200, proposed_per_unit=8,
                         minimum_units=150, status="above_capacity", delta_at_capacity=-80))

    def test_threshold_is_the_first_whole_unit_to_recover_the_baseline(self):
        for price, cost in [(20, 8), (21, 10), (50, 1), (1, 0), (9999999, 9999998)]:
            for scale in [1, 100] if price < 100 else [1]:
                report = pricing.compare_price(101, 20 * scale, 8 * scale, price * scale, cost * scale)
                for metric, target, value in [("revenue", 2020, price), ("contribution", 1212, price - cost)]:
                    required = report[metric]["minimum_units"]
                    self.assertLess((required - 1) * value, target)
                    self.assertGreaterEqual(required * value, target)
                    self.assertEqual(report[metric]["status"], "capacity_unknown")
                    self.assertIsNone(report[metric]["delta_at_capacity"])

    def test_known_zero_and_exact_capacity(self):
        for cap, status in [(0, "above_capacity"), (149, "above_capacity"), (150, "within_capacity")]:
            row = pricing.compare_price(100, 20, 8, 16, 8, cap)["contribution"]
            self.assertEqual(row["status"], status)
            self.assertEqual(row["delta_at_capacity"], (cap - 150) * 8)

    def test_more_volume_cannot_recover_a_zero_or_negative_unit_contribution(self):
        for new_price in [0, 7, 8]:
            report = pricing.compare_price(1, 20, 8, new_price, 8)
            self.assertIsNone(report["contribution"]["minimum_units"])
            self.assertEqual(report["contribution"]["status"], "unreachable")
            if new_price == 0:
                self.assertEqual(report["revenue"]["status"], "unreachable")

    def test_invalid_values_or_loss_making_baseline_are_rejected(self):
        for invalid in [True, -1, "three", 3.5, "0,25", 10**7, "", "1e2"]:
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                pricing.compare_price(10, 20, 5, 15, invalid)
        for units, cost in [(0, 1), (10, 20), (10, 21)]:
            with self.assertRaises(ValueError):
                pricing.compare_price(units, 20, cost, 15, 5)

    def test_unconfirmed_basis_or_unknown_cost_fails_without_a_recommendation(self):
        valid = ["--current", "100", "20", "8", "--proposed", "16", "8"]
        for args in (valid, ["--same-basis", *valid[:-1], "unknown"]):
            result = self.run_cli(*args)
            self.assertEqual(result.returncode, 2)
            self.assertEqual(result.stdout, "")
            self.assertNotIn("Traceback", result.stderr)
