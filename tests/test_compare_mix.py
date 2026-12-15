"""Behavioral checks for Venturemorph's optional aggregate rate comparison."""

import importlib.util
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "skills/venturemorph/scripts/compare_mix.py"
SPEC = importlib.util.spec_from_file_location("venturemorph_mix", SCRIPT)
mix = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(mix)
HEADER = "segment,before_events,before_eligible,after_events,after_eligible\n"
REVERSAL = "total,42,100,68,100\npartner,18,20,64,80\nself,24,80,4,20\n"


class MixTests(unittest.TestCase):
    def compare(self, rows):
        return mix.compare(io.StringIO(HEADER + rows))

    def test_growth_hides_a_decline_in_every_segment(self):
        report = self.compare(REVERSAL)
        self.assertTrue(report["strict_reversal"])
        self.assertEqual(report["change_pp"], 26)
        self.assertEqual(report["within_segments_pp"], -10)
        self.assertEqual(report["audience_mix_pp"], 36)
        self.assertEqual([s["change_pp"] for s in report["segments"]], [-10, -10])

    def test_reversing_periods_with_different_sizes_reverses_both_components(self):
        result = self.compare("total,136,200,42,100\nself,8,40,24,80\npartner,128,160,18,20\n")
        self.assertTrue(result["strict_reversal"])
        self.assertEqual(result["within_segments_pp"], 10)
        self.assertEqual(result["audience_mix_pp"], -36)

    def test_unchanged_mix_and_improving_rates(self):
        result = self.compare("total,3,10,12,20\na,1,2,4,4\nb,2,8,8,16\n")
        self.assertFalse(result["strict_reversal"])
        self.assertEqual(result["within_segments_pp"], 30)
        self.assertEqual(result["audience_mix_pp"], 0)

    def test_flat_segment_blocks_strict_reversal(self):
        result = self.compare("total,42,100,70,100\npartner,18,20,64,80\nself,24,80,6,20\n")
        self.assertGreater(result["change_pp"], 0)
        self.assertLess(result["within_segments_pp"], 0)
        self.assertFalse(result["strict_reversal"])
        self.assertEqual(result["change_pp"], result["within_segments_pp"] + result["audience_mix_pp"])

    def test_changed_mix_with_identical_rates_is_not_a_reversal(self):
        result = self.compare("total,42,100,78,100\npartner,18,20,72,80\nself,24,80,6,20\n")
        self.assertFalse(result["strict_reversal"])
        self.assertEqual(result["within_segments_pp"], 0)
        self.assertEqual(result["audience_mix_pp"], 36)

    def test_no_false_tie_when_segment_rates_round_to_the_same_percentage(self):
        result = self.compare(
            "total,1100001,4000000,1500000,4000000\n"
            "partner,500001,1000000,1500000,3000000\n"
            "self,600000,3000000,0,1000000\n")
        partner = result["segments"][0]
        self.assertEqual(round(partner["before_rate_pct"], 2), round(partner["after_rate_pct"], 2))
        self.assertLess(partner["change_pp"], 0)
        self.assertTrue(result["strict_reversal"])

    def test_refuses_incomplete_or_inconsistent_counts(self):
        for old, new in [("total", "part"), ("42,100", "43,100"), ("68,100", "68,101"),
                         ("self", " Partner "), ("self", ""), ("18,20", "21,20"),
                         ("4,20", "0,0"), ("18,20", ",20"), ("24,80", "24.0,80"),
                         ("4,20", "-1,20"), ("4,20", "4,20,30")]:
            with self.subTest(old=old, new=new), self.assertRaises(ValueError):
                self.compare(REVERSAL.replace(old, new))

    def test_cli_reads_bom_and_refuses_partial_data_without_a_report(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "two periods.csv"
            for total, expected_code in [("42", 0), ("41", 2)]:
                data = HEADER + REVERSAL.replace("42", total)
                path.write_text(data, encoding="utf-8-sig")
                proc = subprocess.run([sys.executable, str(SCRIPT), str(path)], cwd=folder,
                                      capture_output=True, text=True, check=False)
                self.assertEqual(proc.returncode, expected_code, proc.stderr)
                self.assertEqual(path.read_text(encoding="utf-8-sig"), data)
                if expected_code:
                    self.assertEqual(proc.stdout, "")
                    self.assertIn("reconcile", proc.stderr)
                else:
                    self.assertTrue(json.loads(proc.stdout)["strict_reversal"])


if __name__ == "__main__":
    unittest.main()
