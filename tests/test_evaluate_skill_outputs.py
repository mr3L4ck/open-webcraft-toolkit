"""Tests for literal-screening reports over recorded skill outputs."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import evaluate_skill_outputs as evaluator


class OutputEvaluatorTests(unittest.TestCase):
    def setUp(self):
        self.cases = {"cases": [{
            "id": "demo-positive", "skill": "demo-skill", "kind": "positive",
            "must_include": ["verified evidence", "test results"],
            "must_not": ["fake certainty"],
        }]}

    def test_literal_matches_pass_screen(self):
        result = evaluator.evaluate_records(self.cases, [{
            "case_id": "demo-positive", "output": "Verified evidence and actual test results.",
            "human_review": "pass", "host": "Codex", "model": "local",
            "operating_system": "macOS 15", "toolkit_revision": "abc123",
        }])
        row = result["results"][0]
        self.assertEqual(row["mechanical_status"], "pass")
        self.assertEqual(row["human_review"], "pass")

    def test_missing_and_flagged_phrases_are_reported(self):
        result = evaluator.evaluate_records(self.cases, [{
            "case_id": "demo-positive", "output": "Fake certainty without a test.",
        }])
        row = result["results"][0]
        self.assertEqual(row["mechanical_status"], "review")
        self.assertEqual(row["missing_must_include"], ["verified evidence", "test results"])
        self.assertEqual(row["flagged_must_not"], ["fake certainty"])

    def test_require_all_rejects_missing_scenarios(self):
        with self.assertRaisesRegex(ValueError, "missing output records"):
            evaluator.evaluate_records(self.cases, [], require_all=True)

    def test_duplicate_case_records_are_rejected(self):
        record = {"case_id": "demo-positive", "output": "text"}
        with self.assertRaisesRegex(ValueError, "duplicate output record"):
            evaluator.evaluate_records(self.cases, [record, record])

    def test_unknown_case_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "unknown case_id"):
            evaluator.evaluate_records(self.cases, [{"case_id": "unknown", "output": "text"}])

    def test_human_review_state_is_validated(self):
        with self.assertRaisesRegex(ValueError, "human_review must be one of"):
            evaluator.evaluate_records(self.cases, [{
                "case_id": "demo-positive", "output": "text", "human_review": "maybe",
            }])

    def test_report_discloses_phrase_matching_limitations(self):
        result = evaluator.evaluate_records(self.cases, [{
            "case_id": "demo-positive", "output": "Verified evidence and test results.",
        }])
        report = evaluator.build_report(result, created_at="2026-12-09T00:00:00Z")
        self.assertIn("literal phrase matching only", report)
        self.assertIn("human review", report.lower())
        self.assertIn("| OS |", report)
        self.assertIn("Human review: 0 pass, 0 needs review, 0 fail, 1 not reviewed", report)
        self.assertIn("0.0% reviewed", report)

    def test_report_counts_human_review_outcomes(self):
        result = evaluator.evaluate_records(self.cases, [
            {"case_id": "demo-positive", "output": "Verified evidence and test results.", "human_review": "pass"}
        ])
        report = evaluator.build_report(result, created_at="2026-12-09T00:00:00Z")
        self.assertIn("1 pass, 0 needs review, 0 fail, 0 not reviewed", report)
        self.assertIn("100.0% reviewed", report)


if __name__ == "__main__":
    unittest.main(verbosity=2)
