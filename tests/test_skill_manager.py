"""Safety-critical unit tests for the Skill Manager."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import skill_manager


class SkillManagerTests(unittest.TestCase):
    def test_digest_changes_when_file_changes(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "skill"
            folder.mkdir()
            target = folder / "SKILL.md"
            target.write_text("first", encoding="utf-8")
            before = skill_manager.digest(folder)
            target.write_text("second", encoding="utf-8")
            self.assertNotEqual(before, skill_manager.digest(folder))

    def test_digest_rejects_symlink(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "skill"
            root.mkdir()
            external = Path(tmp) / "external"
            external.write_text("outside", encoding="utf-8")
            (root / "linked").symlink_to(external)
            with self.assertRaises(ValueError):
                skill_manager.digest(root)

    def test_codex_and_antigravity_share_project_path(self):
        self.assertEqual(skill_manager.HOSTS["codex"][0],
                         skill_manager.HOSTS["antigravity-cli"][0])

    def test_missing_project_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                skill_manager.base_for("project", Path(tmp) / "missing")

    def test_manifest_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            expected = {"version": 1, "managed": []}
            skill_manager.save_manifest(base, expected)
            self.assertEqual(skill_manager.load_manifest(base), expected)


if __name__ == "__main__":
    unittest.main()
