"""Regression tests for Skill Manager safety, ownership, and filesystem behavior."""
import argparse
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import skill_manager


def make_skill(root, name="example-skill", content="version one"):
    folder = Path(root) / name
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "SKILL.md").write_text(
        "---\nname: " + name + "\ndescription: A test skill package.\n---\n\n" + content + "\n",
        encoding="utf-8",
    )
    return folder


def install_args(project, hosts=None, dry_run=False, overwrite=False, skills=None):
    return argparse.Namespace(
        scope="project",
        project=Path(project),
        host=hosts or ["codex"],
        dry_run=dry_run,
        overwrite=overwrite,
        skills=skills or ["example-skill"],
    )


def uninstall_args(project, hosts=None, dry_run=False):
    return argparse.Namespace(
        scope="project",
        project=Path(project),
        host=hosts,
        dry_run=dry_run,
    )


def verify_args(project, hosts=None):
    return argparse.Namespace(scope="project", project=Path(project), host=hosts)


class SkillManagerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source_root = self.root / "source"
        self.source_root.mkdir()
        self.original_skills = skill_manager.SKILLS
        skill_manager.SKILLS = self.source_root
        self.addCleanup(setattr, skill_manager, "SKILLS", self.original_skills)
        self.source = make_skill(self.source_root)

    def test_digest_changes_when_file_changes(self):
        before = skill_manager.digest(self.source)
        (self.source / "SKILL.md").write_text("changed", encoding="utf-8")
        self.assertNotEqual(before, skill_manager.digest(self.source))

    def test_digest_includes_relative_file_names(self):
        first = self.root / "first"
        second = self.root / "second"
        first.mkdir()
        second.mkdir()
        (first / "SKILL.md").write_text("same", encoding="utf-8")
        (second / "SKILL.md").write_text("same", encoding="utf-8")
        (first / "one.txt").write_text("alpha", encoding="utf-8")
        (second / "two.txt").write_text("alpha", encoding="utf-8")
        self.assertNotEqual(skill_manager.digest(first), skill_manager.digest(second))

    def create_symlink(self, target, link, target_is_directory=False):
        try:
            link.symlink_to(target, target_is_directory=target_is_directory)
        except (OSError, NotImplementedError) as exc:
            self.skipTest("Symlink creation is unavailable: " + str(exc))

    def test_digest_rejects_symlink(self):
        external = self.root / "outside"
        external.write_text("outside", encoding="utf-8")
        self.create_symlink(external, self.source / "linked")
        with self.assertRaises(ValueError):
            skill_manager.digest(self.source)

    def test_digest_requires_skill_md(self):
        empty = self.root / "empty"
        empty.mkdir()
        with self.assertRaises(ValueError):
            skill_manager.digest(empty)

    def test_codex_and_antigravity_share_project_path(self):
        self.assertEqual(
            skill_manager.HOSTS["codex"][0],
            skill_manager.HOSTS["antigravity-cli"][0],
        )

    def test_all_six_install_destinations_match_documented_host_paths(self):
        expected = {
            "codex": (".agents/skills", ".agents/skills"),
            "claude-code": (".claude/skills", ".claude/skills"),
            "opencode": (".opencode/skills", ".config/opencode/skills"),
            "cursor": (".cursor/skills", ".cursor/skills"),
            "vscode": (".github/skills", ".copilot/skills"),
            "antigravity-cli": (".agents/skills", ".gemini/config/skills"),
        }
        self.assertEqual(skill_manager.HOSTS, expected)

    def test_all_six_host_targets_are_present(self):
        self.assertEqual(
            set(skill_manager.HOSTS),
            {"codex", "claude-code", "opencode", "cursor", "vscode", "antigravity-cli"},
        )

    def test_github_cli_is_not_a_host_target(self):
        self.assertNotIn("github-cli", skill_manager.HOSTS)

    def test_missing_project_is_rejected(self):
        with self.assertRaises(ValueError):
            skill_manager.base_for("project", self.root / "missing")

    def test_safe_path_rejects_escape(self):
        with self.assertRaises(ValueError):
            skill_manager.safe_path(self.root, self.root.parent / "escape")

    def test_safe_path_rejects_symlinked_component(self):
        outside = self.root / "outside"
        outside.mkdir()
        self.create_symlink(outside, self.root / ".agents", target_is_directory=True)
        with self.assertRaises(ValueError):
            skill_manager.safe_path(self.root, self.root / ".agents" / "skills")

    def test_manifest_round_trip(self):
        expected = {"version": 1, "managed": []}
        skill_manager.save_manifest(self.root, expected)
        self.assertEqual(skill_manager.load_manifest(self.root), expected)

    def test_manifest_rejects_wrong_version(self):
        with self.assertRaises(ValueError):
            skill_manager.validate_manifest({"version": 99, "managed": []}, "project")

    def test_manifest_rejects_path_traversal(self):
        manifest = {
            "version": 1,
            "managed": [{
                "path": "../outside/example-skill",
                "skill": "example-skill",
                "hash": "a" * 64,
                "hosts": ["codex"],
            }],
        }
        with self.assertRaises(ValueError):
            skill_manager.validate_manifest(manifest, "project")

    def test_manifest_rejects_unsupported_host(self):
        manifest = {
            "version": 1,
            "managed": [{
                "path": ".agents/skills/example-skill",
                "skill": "example-skill",
                "hash": "a" * 64,
                "hosts": ["github-cli"],
            }],
        }
        with self.assertRaises(ValueError):
            skill_manager.validate_manifest(manifest, "project")

    def test_manifest_rejects_non_string_host_entries(self):
        manifest = {
            "version": 1,
            "managed": [{
                "path": ".agents/skills/example-skill",
                "skill": "example-skill",
                "hash": "a" * 64,
                "hosts": [["codex"]],
            }],
        }
        with self.assertRaises(ValueError):
            skill_manager.validate_manifest(manifest, "project")

    def test_manifest_rejects_path_host_mismatch(self):
        manifest = {
            "version": 1,
            "managed": [{
                "path": ".claude/skills/example-skill",
                "skill": "example-skill",
                "hash": "a" * 64,
                "hosts": ["codex"],
            }],
        }
        with self.assertRaises(ValueError):
            skill_manager.validate_manifest(manifest, "project")

    def test_manifest_rejects_duplicate_paths(self):
        entry = {
            "path": ".agents/skills/example-skill",
            "skill": "example-skill",
            "hash": "a" * 64,
            "hosts": ["codex"],
        }
        with self.assertRaises(ValueError):
            skill_manager.validate_manifest({"version": 1, "managed": [entry, dict(entry)]}, "project")

    def test_dry_run_does_not_create_directories_or_manifest(self):
        self.assertEqual(skill_manager.install(install_args(self.root, dry_run=True)), 0)
        self.assertFalse((self.root / ".agents").exists())
        self.assertFalse(skill_manager.manifest_file(self.root).exists())

    def test_install_copies_skill_and_records_manifest(self):
        self.assertEqual(skill_manager.install(install_args(self.root)), 0)
        destination = self.root / ".agents" / "skills" / "example-skill"
        self.assertTrue((destination / "SKILL.md").is_file())
        manifest = skill_manager.load_manifest(self.root)
        self.assertEqual(len(manifest["managed"]), 1)
        self.assertEqual(
            manifest["managed"][0]["hosts"],
            ["antigravity-cli", "codex", "cursor", "opencode"],
        )
        self.assertEqual(manifest["managed"][0]["hash"], skill_manager.digest(destination))

    def test_install_is_idempotent(self):
        skill_manager.install(install_args(self.root))
        before = skill_manager.manifest_file(self.root).read_text(encoding="utf-8")
        self.assertEqual(skill_manager.install(install_args(self.root)), 0)
        after = skill_manager.manifest_file(self.root).read_text(encoding="utf-8")
        self.assertEqual(before, after)

    def test_unmanaged_identical_folder_is_not_claimed(self):
        import shutil
        destination = self.root / ".agents" / "skills" / "example-skill"
        destination.parent.mkdir(parents=True)
        shutil.copytree(self.source, destination)
        self.assertEqual(skill_manager.install(install_args(self.root)), 0)
        self.assertFalse(skill_manager.manifest_file(self.root).exists())

    def test_existing_different_folder_is_skipped_by_default(self):
        destination = self.root / ".agents" / "skills" / "example-skill"
        destination.mkdir(parents=True)
        (destination / "SKILL.md").write_text("user content", encoding="utf-8")
        self.assertEqual(skill_manager.install(install_args(self.root)), 0)
        self.assertEqual((destination / "SKILL.md").read_text(encoding="utf-8"), "user content")
        self.assertFalse(skill_manager.manifest_file(self.root).exists())

    def test_overwrite_preserves_backup(self):
        destination = self.root / ".agents" / "skills" / "example-skill"
        destination.mkdir(parents=True)
        (destination / "SKILL.md").write_text("user content", encoding="utf-8")
        self.assertEqual(skill_manager.install(install_args(self.root, overwrite=True)), 0)
        backup = destination.with_name("example-skill.owct-backup")
        self.assertEqual((backup / "SKILL.md").read_text(encoding="utf-8"), "user content")
        self.assertEqual(skill_manager.digest(destination), skill_manager.digest(self.source))

    def test_overwrite_refuses_existing_backup_without_mutation(self):
        destination = self.root / ".agents" / "skills" / "example-skill"
        destination.mkdir(parents=True)
        (destination / "SKILL.md").write_text("user content", encoding="utf-8")
        backup = destination.with_name("example-skill.owct-backup")
        backup.mkdir()
        (backup / "keep.txt").write_text("keep", encoding="utf-8")
        with self.assertRaises(ValueError):
            skill_manager.install(install_args(self.root, overwrite=True))
        self.assertEqual((destination / "SKILL.md").read_text(encoding="utf-8"), "user content")
        self.assertTrue((backup / "keep.txt").is_file())

    def test_install_refuses_symlinked_target_parent(self):
        outside = self.root / "outside"
        outside.mkdir()
        self.create_symlink(outside, self.root / ".agents", target_is_directory=True)
        with self.assertRaises(ValueError):
            skill_manager.install(install_args(self.root))
        self.assertEqual(list(outside.iterdir()), [])

    def test_install_rolls_back_when_staging_copy_fails(self):
        with mock.patch.object(skill_manager.shutil, "copytree", side_effect=OSError("simulated copy failure")):
            with self.assertRaises(OSError):
                skill_manager.install(install_args(self.root))
        self.assertFalse((self.root / ".agents").exists())
        self.assertFalse(skill_manager.manifest_file(self.root).exists())

    def test_shared_project_path_tracks_both_hosts_once(self):
        skill_manager.install(install_args(self.root, hosts=["codex", "antigravity-cli"]))
        manifest = skill_manager.load_manifest(self.root)
        self.assertEqual(len(manifest["managed"]), 1)
        self.assertEqual(
            manifest["managed"][0]["hosts"],
            ["antigravity-cli", "codex", "cursor", "opencode"],
        )

    def test_uninstall_one_shared_host_retains_package(self):
        skill_manager.install(install_args(self.root, hosts=["codex", "antigravity-cli"]))
        skill_manager.uninstall(uninstall_args(self.root, hosts=["codex"]))
        destination = self.root / ".agents" / "skills" / "example-skill"
        self.assertTrue(destination.is_dir())
        manifest = skill_manager.load_manifest(self.root)
        self.assertEqual(
            manifest["managed"][0]["hosts"],
            ["antigravity-cli", "codex", "cursor", "opencode"],
        )

    def test_uninstall_removes_shared_package_only_when_all_consumers_are_selected(self):
        skill_manager.install(install_args(self.root, hosts=["codex", "antigravity-cli"]))
        skill_manager.uninstall(uninstall_args(self.root, hosts=["codex"]))
        self.assertTrue((self.root / ".agents" / "skills" / "example-skill").is_dir())
        skill_manager.uninstall(
            uninstall_args(
                self.root,
                hosts=["codex", "antigravity-cli", "cursor", "opencode"],
            )
        )
        self.assertFalse((self.root / ".agents" / "skills" / "example-skill").exists())
        self.assertEqual(skill_manager.load_manifest(self.root)["managed"], [])

    def test_uninstall_all_removes_unchanged_package(self):
        skill_manager.install(install_args(self.root))
        self.assertEqual(skill_manager.uninstall(uninstall_args(self.root)), 0)
        self.assertFalse((self.root / ".agents" / "skills" / "example-skill").exists())
        self.assertEqual(skill_manager.load_manifest(self.root)["managed"], [])

    def test_broad_uninstall_never_deletes_an_orphaned_modified_package(self):
        skill_manager.install(install_args(self.root))
        destination = self.root / ".agents" / "skills" / "example-skill"
        (destination / "SKILL.md").write_text("user customization", encoding="utf-8")
        skill_manager.uninstall(uninstall_args(self.root))
        self.assertEqual(skill_manager.load_manifest(self.root)["managed"][0]["hosts"], [])
        (destination / "SKILL.md").write_bytes((self.source / "SKILL.md").read_bytes())
        skill_manager.uninstall(uninstall_args(self.root))
        self.assertTrue(destination.is_dir())
        self.assertEqual(len(skill_manager.load_manifest(self.root)["managed"]), 1)

    def test_uninstall_rolls_back_if_manifest_write_fails(self):
        skill_manager.install(install_args(self.root))
        destination = self.root / ".agents" / "skills" / "example-skill"
        original_save = skill_manager.save_manifest
        with mock.patch.object(
            skill_manager,
            "save_manifest",
            side_effect=OSError("simulated manifest write failure"),
        ):
            with self.assertRaises(OSError):
                skill_manager.uninstall(uninstall_args(self.root))
        self.assertTrue(destination.is_dir())
        self.assertTrue((destination / "SKILL.md").is_file())
        self.assertEqual(len(skill_manager.load_manifest(self.root)["managed"]), 1)

    def test_uninstall_rolls_back_prior_moves_if_later_move_fails(self):
        skill_manager.install(
            install_args(self.root, hosts=["claude-code", "vscode"])
        )
        first = self.root / ".claude" / "skills" / "example-skill"
        second = self.root / ".github" / "skills" / "example-skill"
        original_replace = skill_manager.os.replace
        calls = {"count": 0}

        def fail_second_move(src, dst):
            calls["count"] += 1
            if calls["count"] == 2:
                raise OSError("simulated second removal failure")
            return original_replace(src, dst)

        with mock.patch.object(skill_manager.os, "replace", side_effect=fail_second_move):
            with self.assertRaises(OSError):
                skill_manager.uninstall(
                    uninstall_args(self.root, hosts=["claude-code", "opencode", "vscode"])
                )
        self.assertTrue(first.is_dir())
        self.assertTrue(second.is_dir())
        self.assertEqual(len(skill_manager.load_manifest(self.root)["managed"]), 2)

    def test_uninstall_preserves_modified_package(self):
        skill_manager.install(install_args(self.root))
        destination = self.root / ".agents" / "skills" / "example-skill"
        (destination / "SKILL.md").write_text("user customization", encoding="utf-8")
        self.assertEqual(skill_manager.uninstall(uninstall_args(self.root)), 0)
        self.assertTrue(destination.is_dir())
        entry = skill_manager.load_manifest(self.root)["managed"][0]
        self.assertEqual(entry["hosts"], [])

    def test_orphaned_modified_package_is_not_removed_by_unrelated_host(self):
        skill_manager.install(install_args(self.root))
        destination = self.root / ".agents" / "skills" / "example-skill"
        (destination / "SKILL.md").write_text("user customization", encoding="utf-8")
        skill_manager.uninstall(uninstall_args(self.root))
        self.assertEqual(skill_manager.load_manifest(self.root)["managed"][0]["hosts"], [])
        # Restore exact canonical bytes, then target an unrelated host.
        (destination / "SKILL.md").write_bytes((self.source / "SKILL.md").read_bytes())
        self.assertEqual(
            skill_manager.uninstall(uninstall_args(self.root, hosts=["claude-code"])),
            0,
        )
        self.assertTrue(destination.is_dir())
        self.assertEqual(len(skill_manager.load_manifest(self.root)["managed"]), 1)

    def test_uninstall_dry_run_preserves_files_and_manifest(self):
        skill_manager.install(install_args(self.root))
        destination = self.root / ".agents" / "skills" / "example-skill"
        before = skill_manager.manifest_file(self.root).read_text(encoding="utf-8")
        self.assertEqual(skill_manager.uninstall(uninstall_args(self.root, dry_run=True)), 0)
        self.assertTrue(destination.is_dir())
        self.assertEqual(skill_manager.manifest_file(self.root).read_text(encoding="utf-8"), before)

    def test_verify_reports_modified_content(self):
        skill_manager.install(install_args(self.root))
        destination = self.root / ".agents" / "skills" / "example-skill"
        (destination / "SKILL.md").write_text("changed", encoding="utf-8")
        self.assertEqual(skill_manager.verify(verify_args(self.root)), 1)

    def test_verify_can_filter_by_host(self):
        skill_manager.install(install_args(self.root, hosts=["codex", "antigravity-cli"]))
        self.assertEqual(skill_manager.verify(verify_args(self.root, hosts=["antigravity-cli"])), 0)

    def test_discovery_registry_tracks_compatibility_consumers(self):
        self.assertEqual(
            skill_manager.discovering_hosts(".agents/skills", "project"),
            ["antigravity-cli", "codex", "cursor", "opencode"],
        )
        self.assertEqual(
            skill_manager.discovering_hosts(".claude/skills", "project"),
            ["claude-code", "cursor", "opencode"],
        )
        self.assertEqual(
            skill_manager.discovering_hosts(".github/skills", "project"),
            ["vscode"],
        )

    def test_different_hosts_use_distinct_project_paths(self):
        cases = {
            "claude-code": ".claude/skills",
            "opencode": ".opencode/skills",
            "cursor": ".cursor/skills",
            "vscode": ".github/skills",
        }
        for host, relative in cases.items():
            project = self.root / host
            project.mkdir()
            skill_manager.install(install_args(project, hosts=[host]))
            self.assertTrue((project / relative / "example-skill" / "SKILL.md").is_file())

    def test_manifest_symlink_is_rejected(self):
        outside = self.root / "outside.json"
        outside.write_text('{"version":1,"managed":[]}', encoding="utf-8")
        metadata = self.root / ".owct"
        metadata.mkdir()
        self.create_symlink(outside, metadata / "installer-manifest.json")
        with self.assertRaises(ValueError):
            skill_manager.load_manifest(self.root)


    def test_install_rolls_back_all_stages_when_later_copy_fails(self):
        original_copytree = skill_manager.shutil.copytree
        calls = {"count": 0}

        def fail_second_copy(source, destination, *args, **kwargs):
            calls["count"] += 1
            if calls["count"] == 2:
                raise OSError("simulated second-stage failure")
            return original_copytree(source, destination, *args, **kwargs)

        with mock.patch.object(skill_manager.shutil, "copytree", side_effect=fail_second_copy):
            with self.assertRaises(OSError):
                skill_manager.install(
                    install_args(self.root, hosts=["codex", "claude-code"])
                )
        self.assertFalse((self.root / ".agents").exists())
        self.assertFalse((self.root / ".claude").exists())
        self.assertFalse(skill_manager.manifest_file(self.root).exists())

    def test_overwrite_rolls_back_if_later_commit_fails(self):
        destinations = [
            self.root / ".agents" / "skills" / "example-skill",
            self.root / ".claude" / "skills" / "example-skill",
        ]
        for index, destination in enumerate(destinations, start=1):
            destination.mkdir(parents=True)
            (destination / "SKILL.md").write_text(
                "user version " + str(index), encoding="utf-8"
            )

        original_replace = skill_manager.os.replace
        calls = {"count": 0}

        def fail_second_install(src, dst):
            calls["count"] += 1
            if calls["count"] == 4:
                raise OSError("simulated second destination failure")
            return original_replace(src, dst)

        with mock.patch.object(skill_manager.os, "replace", side_effect=fail_second_install):
            with self.assertRaises(OSError):
                skill_manager.install(
                    install_args(
                        self.root,
                        hosts=["codex", "claude-code"],
                        overwrite=True,
                    )
                )

        for index, destination in enumerate(destinations, start=1):
            self.assertEqual(
                (destination / "SKILL.md").read_text(encoding="utf-8"),
                "user version " + str(index),
            )
            self.assertFalse(destination.with_name("example-skill.owct-backup").exists())
        self.assertFalse(skill_manager.manifest_file(self.root).exists())

    def test_user_discovery_tracks_cursor_and_opencode_compatibility(self):
        self.assertEqual(
            skill_manager.discovering_hosts(".agents/skills", "user"),
            ["codex", "cursor", "opencode"],
        )
        self.assertEqual(
            skill_manager.discovering_hosts(".claude/skills", "user"),
            ["claude-code", "cursor", "opencode"],
        )

    def test_user_scope_uses_home_directory(self):
        with mock.patch.object(Path, "home", return_value=self.root):
            self.assertEqual(
                skill_manager.base_for("user", self.root / "ignored-project"),
                self.root.resolve(),
            )
            self.assertEqual(
                skill_manager.target_root(self.root, "codex", "user"),
                self.root / ".agents" / "skills",
            )
            self.assertEqual(
                skill_manager.target_root(self.root, "antigravity-cli", "user"),
                self.root / ".gemini" / "config" / "skills",
            )

    def test_manifest_rejects_duplicate_host_associations(self):
        entry = {
            "path": ".agents/skills/example-skill",
            "skill": "example-skill",
            "hash": "a" * 64,
            "hosts": ["codex", "codex"],
        }
        with self.assertRaises(ValueError):
            skill_manager.validate_manifest({"version": 1, "managed": [entry]}, "project")


if __name__ == "__main__":
    unittest.main(verbosity=2)
