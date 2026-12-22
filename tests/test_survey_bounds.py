"""Check the survey CLI against all possible completions of small cohorts."""

from itertools import product
import json
from pathlib import Path
import subprocess
import sys
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "skills/venturemorph/scripts/survey_bounds.py"


class SurveyBoundsTests(unittest.TestCase):
    def invoke(self, eligible, invited, responses, yes, threshold):
        return subprocess.run(
            [sys.executable, "-I", "-B", str(SCRIPT), "--eligible", str(eligible),
             "--invited", str(invited), "--responses", str(responses),
             "--yes", str(yes), "--threshold", str(threshold)],
            capture_output=True, text=True, check=False, timeout=10)

    def report(self, *args):
        proc = self.invoke(*args)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return json.loads(proc.stdout)

    def test_response_share_does_not_settle_the_eligible_cohort_decision(self):
        report = self.report(100, 80, 40, 32, 60)
        self.assertEqual(report["respondent_percent"], 80)
        self.assertEqual((report["unanswered"], report["uninvited"]), (40, 20))
        self.assertEqual(report["invited"]["min_percent"], 40)
        self.assertEqual(report["invited"]["max_percent"], 90)
        self.assertEqual(report["eligible"]["min_percent"], 32)
        self.assertEqual(report["eligible"]["max_percent"], 92)
        self.assertEqual(report["decision"], "unresolved")
        self.assertEqual((report["yes_needed"], report["no_needed"]), (28, 33))

    def test_no_responses_leave_the_full_range_open(self):
        report = self.report(7, 4, 0, 0, 50)
        self.assertIsNone(report["respondent_percent"])
        for group in ("eligible", "invited"):
            self.assertEqual(report[group]["min_percent"], 0)
            self.assertEqual(report[group]["max_percent"], 100)
        self.assertEqual(report["decision"], "unresolved")
        self.assertEqual((report["yes_needed"], report["no_needed"]), (4, 4))

    def test_rounded_percentages_do_not_decide_a_one_vote_margin(self):
        total = 10**12
        for missing, decision in [(0, "unreachable"), (1, "unresolved")]:
            with self.subTest(missing=missing):
                report = self.report(total, total, total - missing, total // 2 - 1, 50)
                self.assertEqual(report["eligible"]["min_percent"], 50)
                self.assertEqual(report["eligible"]["max_percent"], 50)
                self.assertEqual(report["required_yes"], total // 2)
                self.assertEqual(report["eligible"]["min_yes"], total // 2 - 1)
                self.assertEqual(report["eligible"]["max_yes"], total // 2 - 1 + missing)
                self.assertEqual(report["decision"], decision)
                if missing:
                    self.assertEqual((report["yes_needed"], report["no_needed"]), (1, 1))

    def test_all_completions_include_people_who_were_never_invited(self):
        for eligible, invited, responses, yes, threshold in [
                (5, 3, 3, 3, 61), (5, 3, 3, 3, 60), (5, 4, 3, 1, 61),
                (6, 4, 2, 1, 50), (3, 2, 1, 1, 100), (3, 3, 3, 0, 1)]:
            with self.subTest(eligible=eligible, yes=yes, threshold=threshold):
                report = self.report(eligible, invited, responses, yes, threshold)
                outcomes = {True: [], False: []}
                for rest in product((0, 1), repeat=eligible - responses):
                    passes = (yes + sum(rest)) * 100 >= threshold * eligible
                    outcomes[passes].append(rest.count(int(passes)))
                if outcomes[True] and outcomes[False]:
                    self.assertEqual(report["decision"], "unresolved")
                    self.assertEqual(report["yes_needed"], min(outcomes[True]))
                    self.assertEqual(report["no_needed"], min(outcomes[False]))
                else:
                    self.assertEqual(report["decision"], "met" if outcomes[True] else "unreachable")
                    self.assertIsNone(report["yes_needed"])
                    self.assertIsNone(report["no_needed"])

    def test_invalid_counts_or_threshold_return_usage_error_without_partial_json(self):
        for args in [(0, 0, 0, 0, 50), (1, 0, 0, 0, 50), (1, 2, 1, 1, 50),
                     (2, 1, 2, 1, 50), (2, 2, 1, 2, 50), (2, 2, 1, -1, 50),
                     (2, 2, 1, "0.5", 50), (10**12 + 1, 2, 1, 1, 50),
                     (2, 2, 1, 1, 0), (2, 2, 1, 1, 101), (2, 2, 1, 1, "1.2")]:
            with self.subTest(args=args):
                proc = self.invoke(*args)
                self.assertEqual(proc.returncode, 2, proc.stderr)
                self.assertEqual(proc.stdout, "")
                self.assertTrue(proc.stderr.strip())
                self.assertNotIn("Traceback", proc.stderr)


if __name__ == "__main__":
    unittest.main()
