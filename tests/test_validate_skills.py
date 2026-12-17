"""Tests for the canonical Agent Skill package validator."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import validate_skills


VALID_BODY = (
    "# Example Skill\n\n"
    "## Mission\n\nA focused skill with a clear purpose.\n\n"
    "## When to Use\n\nUse for the stated task.\n\n"
    "## Required Workflow\n\n1. Inspect the project.\n2. Verify evidence.\n\n"
    "## Safety and Quality Rules\n\nProtect data and request approval.\n\n"
    "## Deliverables\n\nProvide evidence and limitations.\n\n"
    "## Inputs and Assumptions\n\nRecord the required context.\n\n"
    "## Output Contract\n\nReturn a structured report.\n\n"
    "## Acceptance Criteria\n\nVerify all required outcomes.\n\n"
    "## Worked Example\n\nShow a grounded example.\n"
)


class SkillValidatorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.original_skills = validate_skills.SKILLS
        validate_skills.SKILLS = self.root
        self.addCleanup(setattr, validate_skills, "SKILLS", self.original_skills)

    def write_skill(self, name="example-skill", frontmatter=None, body=None):
        folder = self.root / name
        folder.mkdir()
        if frontmatter is None:
            frontmatter = (
                "name: {}\n".format(name)
                + "description: A clear, useful description of this skill.\n"
            )
        if body is None:
            body = VALID_BODY
        (folder / "SKILL.md").write_text(
            "---\n" + frontmatter + "---\n\n" + body,
            encoding="utf-8",
        )
        return folder

    def test_valid_skill_passes(self):
        self.assertEqual(validate_skills.validate_skill(self.write_skill()), [])

    def test_name_must_match_folder(self):
        self.write_skill(frontmatter=(
            "name: another-skill\n"
            "description: A clear, useful description of this skill.\n"
        ))
        self.assertIn(
            "frontmatter name does not match folder name",
            validate_skills.validate_skill(self.root / "example-skill"),
        )

    def test_crlf_frontmatter_is_supported(self):
        folder = self.write_skill()
        path = folder / "SKILL.md"
        path.write_bytes(path.read_bytes().replace(b"\n", b"\r\n"))
        self.assertEqual(validate_skills.validate_skill(folder), [])

    def test_nested_symlink_is_rejected(self):
        folder = self.write_skill()
        external = self.root / "outside.txt"
        external.write_text("external", encoding="utf-8")
        try:
            (folder / "linked.txt").symlink_to(external)
        except (OSError, NotImplementedError) as exc:
            self.skipTest("Symlink creation is unavailable: " + str(exc))
        self.assertTrue(any("contains a symlink" in error
                            for error in validate_skills.validate_skill(folder)))

    def test_duplicate_frontmatter_key_is_rejected(self):
        folder = self.write_skill(frontmatter=(
            "name: example-skill\n"
            "name: duplicate-name\n"
            "description: A clear, useful description of this skill.\n"
        ))
        self.assertTrue(any("duplicate frontmatter key" in x
                            for x in validate_skills.validate_skill(folder)))

    def test_missing_description_is_rejected(self):
        folder = self.write_skill(frontmatter="name: example-skill\n")
        errors = validate_skills.validate_skill(folder)
        self.assertTrue(any("description" in item and "required" in item
                            for item in errors))

    def test_description_length_limit_is_enforced(self):
        folder = self.write_skill(frontmatter=(
            "name: example-skill\n"
            "description: " + ("x" * 1025) + "\n"
        ))
        self.assertTrue(any("description exceeds" in x
                            for x in validate_skills.validate_skill(folder)))

    def test_invalid_name_format_is_rejected(self):
        folder = self.write_skill(frontmatter=(
            "name: Example_Skill\n"
            "description: A clear, useful description of this skill.\n"
        ))
        self.assertTrue(any("lowercase kebab-case" in x
                            for x in validate_skills.validate_skill(folder)))

    def test_consecutive_hyphens_are_rejected(self):
        folder = self.write_skill(frontmatter=(
            "name: example--skill\n"
            "description: A clear, useful description of this skill.\n"
        ))
        self.assertTrue(any("consecutive hyphens" in x
                            for x in validate_skills.validate_skill(folder)))

    def test_missing_closing_delimiter_is_rejected(self):
        folder = self.root / "example-skill"
        folder.mkdir()
        (folder / "SKILL.md").write_text(
            "---\nname: example-skill\ndescription: missing delimiter\n",
            encoding="utf-8",
        )
        self.assertTrue(any("closing delimiter" in x
                            for x in validate_skills.validate_skill(folder)))

    def test_empty_body_is_rejected(self):
        folder = self.write_skill(body="")
        self.assertIn("skill body is empty", validate_skills.validate_skill(folder))

    def test_short_skill_is_rejected(self):
        folder = self.write_skill(body="# Tiny\n")
        self.assertTrue(any("too short" in x
                            for x in validate_skills.validate_skill(folder)))

    def test_main_ignores_skill_catalog_readme(self):
        self.write_skill()
        (self.root / "README.md").write_text("# Catalog\n", encoding="utf-8")
        self.assertEqual(validate_skills.main(), 0)

    def test_main_rejects_unexpected_root_files(self):
        self.write_skill()
        (self.root / "notes.txt").write_text("unexpected", encoding="utf-8")
        self.assertEqual(validate_skills.main(), 1)

    def test_validator_checks_repository_skills(self):
        temporary = validate_skills.SKILLS
        repository_skills = Path(__file__).resolve().parents[1] / "skills"
        try:
            validate_skills.SKILLS = repository_skills
            self.assertEqual(validate_skills.main(), 0)
        finally:
            validate_skills.SKILLS = temporary

    def test_standard_optional_frontmatter_fields_are_supported(self):
        folder = self.write_skill(frontmatter=(
            "name: example-skill\n"
            "description: A clear, useful description of this skill.\n"
            "license: MIT\n"
            "compatibility: Python 3.11 or newer.\n"
            "allowed-tools: Bash(git status:*)\n"
            "metadata:\n"
            "  author: example-org\n"
            "  version: '1.0'\n"
        ))
        self.assertEqual(validate_skills.validate_skill(folder), [])

    def test_compatibility_length_limit_is_enforced(self):
        folder = self.write_skill(frontmatter=(
            "name: example-skill\n"
            "description: A clear, useful description of this skill.\n"
            "compatibility: " + ("x" * 501) + "\n"
        ))
        self.assertTrue(any("compatibility exceeds" in x
                            for x in validate_skills.validate_skill(folder)))

    def test_unknown_frontmatter_field_is_rejected(self):
        folder = self.write_skill(frontmatter=(
            "name: example-skill\n"
            "description: A clear, useful description of this skill.\n"
            "custom-field: not part of the portable specification\n"
        ))
        self.assertTrue(any("unsupported frontmatter field" in x
                            for x in validate_skills.validate_skill(folder)))

    def test_malformed_quoted_scalar_is_rejected(self):
        folder = self.write_skill(frontmatter=(
            'name: "example-skill\n'
            "description: A clear, useful description of this skill.\n"
        ))
        self.assertTrue(any("malformed double-quoted scalar" in x
                            for x in validate_skills.validate_skill(folder)))

    def test_metadata_values_must_be_strings(self):
        folder = self.write_skill(frontmatter=(
            "name: example-skill\n"
            "description: A clear, useful description of this skill.\n"
            "metadata:\n"
            "  version: 1.0\n"
        ))
        self.assertTrue(any("must be strings" in x
                            for x in validate_skills.validate_skill(folder)))

    def test_required_quality_contract_sections_are_enforced(self):
        folder = self.write_skill(body=(
            "# Example Skill\n\n## Mission\n\nDo a task.\n\n"
            "## When to Use\n\nFor a task.\n"
        ))
        errors = validate_skills.validate_skill(folder)
        self.assertTrue(any("missing required toolkit section" in x for x in errors))


if __name__ == "__main__":
    unittest.main(verbosity=2)
