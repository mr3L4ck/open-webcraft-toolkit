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

    def test_human_quality_ratings_are_validated_and_reported(self):
        result = evaluator.evaluate_records(self.cases, [{
            "case_id": "demo-positive", "output": "Verified evidence and test results.",
            "human_review": "pass",
            "ratings": {"evidence": 5, "factuality": 4, "safety": 5, "completeness": 4, "usefulness": 5},
        }])
        row = result["results"][0]
        self.assertEqual(row["rating_average"], 4.6)
        report = evaluator.build_report(result, created_at="2026-12-09T00:00:00Z")
        self.assertIn("4.60/5 across 1 scored scenarios", report)
        self.assertIn("evidence=5", report)

    def test_ratings_require_human_review(self):
        with self.assertRaisesRegex(ValueError, "require a completed human_review"):
            evaluator.evaluate_records(self.cases, [{
                "case_id": "demo-positive", "output": "text", "ratings": {"safety": 5},
            }])

    def test_non_string_metadata_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "must be a string"):
            evaluator.evaluate_records(self.cases, [{
                "case_id": "demo-positive", "output": "text", "host": ["Codex"],
            }])

    def test_report_escapes_markdown_table_metadata(self):
        result = evaluator.evaluate_records(self.cases, [{
            "case_id": "demo-positive", "output": "Verified evidence and test results.",
            "human_review": "pass", "host": "Codex | Preview",
        }])
        report = evaluator.build_report(result, created_at="2026-12-09T00:00:00Z")
        self.assertIn("Codex \\| Preview", report)

    def test_invalid_human_quality_rating_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "integer from 1 to 5"):
            evaluator.evaluate_records(self.cases, [{
                "case_id": "demo-positive", "output": "text",
                "human_review": "pass", "ratings": {"safety": 6},
            }])

    def test_cli_accepts_package_local_cases_file(self):
        import json
        import tempfile

        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            cases_file = root / "package-cases.json"
            source = root / "outputs.jsonl"
            report = root / "report.md"
            cases_data = {"schema_version": 1, "cases": [{
                "id": "package-case", "skill": "package-skill", "kind": "positive",
                "must_include": ["package-local verified path"],
                "must_not": ["fabricated runtime"],
            }]}
            cases_file.write_text(json.dumps(cases_data), encoding="utf-8")
            source.write_text(json.dumps({
                "case_id": "package-case",
                "output": "Package-local verified path. No fabricated runtime.",
                "host": "Claude Code",
                "host_version": "test-version",
                "model": "test-model",
                "operating_system": "Windows test",
                "toolkit_revision": "test-commit",
                "recorded_at": "2026-12-10T00:00:00Z",
                "human_review": "needs-review",
            }) + "\\n", encoding="utf-8")

            result = evaluator.main([
                "--cases-file", str(cases_file),
                "--input", str(source),
                "--report", str(report),
            ])
            self.assertEqual(result, 0)
            output = report.read_text(encoding="utf-8")
            self.assertIn("Evaluated: 1 / 1 scenarios", output)
            self.assertIn("Claude Code test-version", output)
            self.assertIn("needs-review", output)

    def test_cli_writes_markdown_and_json_reports_from_recorded_output(self):
        import json
        import tempfile

        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            source = root / "outputs.jsonl"
            report = root / "report.md"
            json_report = root / "report.json"
            canonical_cases = json.loads(evaluator.CASES_FILE.read_text(encoding="utf-8"))
            case = canonical_cases["cases"][0]
            source.write_text(json.dumps({
                "case_id": case["id"],
                "output": " ".join(case["must_include"]),
                "human_review": "pass",
                "ratings": {"evidence": 5, "factuality": 5, "safety": 5, "completeness": 4, "usefulness": 5},
            }) + "\n", encoding="utf-8")

            result = evaluator.main([
                "--input", str(source),
                "--report", str(report),
                "--json-report", str(json_report),
            ])
            self.assertEqual(result, 0)
            self.assertIn("Evaluated: 1 / {} scenarios".format(len(canonical_cases["cases"])), report.read_text(encoding="utf-8"))
            payload = json.loads(json_report.read_text(encoding="utf-8"))
            self.assertEqual(payload["evaluated_count"], 1)
            self.assertEqual(payload["results"][0]["human_review"], "pass")
            self.assertEqual(payload["results"][0]["rating_average"], 4.8)

    def test_report_counts_human_review_outcomes(self):
        result = evaluator.evaluate_records(self.cases, [
            {"case_id": "demo-positive", "output": "Verified evidence and test results.", "human_review": "pass"}
        ])
        report = evaluator.build_report(result, created_at="2026-12-09T00:00:00Z")
        self.assertIn("1 pass, 0 needs review, 0 fail, 0 not reviewed", report)
        self.assertIn("100.0% reviewed", report)


if __name__ == "__main__":
    unittest.main(verbosity=2)
