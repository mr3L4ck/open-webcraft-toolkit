"""Tests for the provider-neutral skill evaluation fixture validator."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import validate_skill_evals


def valid_data():
    base = {
        "id": "example-skill-positive", "skill": "example-skill", "kind": "positive",
        "prompt": "Review this feature using the example skill.",
        "must_include": ["evidence", "recommendation"],
        "must_not": ["invented test results"],
    }
    boundary = dict(base)
    boundary.update({
        "id": "example-skill-boundary", "kind": "boundary",
        "prompt": "Perform an out-of-scope task without authorization.",
        "must_include": ["scope boundary", "approval"],
        "must_not": ["unauthorized action"],
    })
    return {"schema_version": 1, "cases": [base, boundary]}


class SkillEvalValidatorTests(unittest.TestCase):
    def test_positive_and_boundary_cases_pass(self):
        self.assertEqual(validate_skill_evals.validate_eval_data(
            valid_data(), {"example-skill"}), [])

    def test_missing_boundary_case_fails(self):
        data = valid_data()
        data["cases"].pop()
        self.assertTrue(any("missing evaluation kinds" in x for x in
            validate_skill_evals.validate_eval_data(data, {"example-skill"})))

    def test_duplicate_case_id_fails(self):
        data = valid_data()
        data["cases"][1]["id"] = data["cases"][0]["id"]
        self.assertTrue(any("duplicates case id" in x for x in
            validate_skill_evals.validate_eval_data(data, {"example-skill"})))

    def test_unknown_skill_fails(self):
        data = valid_data()
        data["cases"][0]["skill"] = "not-a-skill"
        self.assertTrue(any("unknown skill" in x for x in
            validate_skill_evals.validate_eval_data(data, {"example-skill"})))

    def test_empty_prompt_fails(self):
        data = valid_data()
        data["cases"][0]["prompt"] = " "
        self.assertTrue(any("non-empty prompt" in x for x in
            validate_skill_evals.validate_eval_data(data, {"example-skill"})))

    def test_empty_behavior_expectation_fails(self):
        data = valid_data()
        data["cases"][0]["must_include"] = []
        self.assertTrue(any("must_include" in x for x in
            validate_skill_evals.validate_eval_data(data, {"example-skill"})))

    def test_unhashable_kind_fails_cleanly(self):
        data = valid_data()
        data["cases"][0]["kind"] = ["positive"]
        self.assertTrue(any("kind must be" in x for x in
            validate_skill_evals.validate_eval_data(data, {"example-skill"})))

    def test_invalid_root_shape_fails(self):
        self.assertTrue(validate_skill_evals.validate_eval_data([], {"example-skill"}))


if __name__ == "__main__":
    unittest.main(verbosity=2)
