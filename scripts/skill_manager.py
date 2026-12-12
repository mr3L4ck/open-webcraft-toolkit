#!/usr/bin/env python3
"""Safely install and manage Open WebCraft Toolkit skills for supported agent hosts.

The installer is local-only, uses the Python standard library, and never downloads
or executes skill code. It tracks ownership so uninstall only removes unchanged
packages that this tool installed.
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import stat
import sys
import tempfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
MANIFEST_VERSION = 1
SKILL_NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")

# Project and user discovery paths are host-specific. Codex and Antigravity
# intentionally share the project-level .agents/skills directory.
HOSTS = {
    "codex": (".agents/skills", ".agents/skills"),
    "claude-code": (".claude/skills", ".claude/skills"),
    "opencode": (".opencode/skills", ".config/opencode/skills"),
    "cursor": (".cursor/skills", ".cursor/skills"),
    "vscode": (".github/skills", ".copilot/skills"),
    "antigravity-cli": (".agents/skills", ".gemini/config/skills"),
}

# Actual discovery sources, including compatibility paths. A package placed in
# a shared source is visible to every host listed here, whether or not that host
# was explicitly named in the install command.
DISCOVERY_PATHS = {
    "project": {
        "codex": (".agents/skills",),
        "claude-code": (".claude/skills",),
        "opencode": (".opencode/skills", ".claude/skills", ".agents/skills"),
        "cursor": (".cursor/skills", ".agents/skills", ".claude/skills"),
        "vscode": (".github/skills",),
        "antigravity-cli": (".agents/skills",),
    },
    "user": {
        "codex": (".agents/skills",),
        "claude-code": (".claude/skills",),
        "opencode": (".config/opencode/skills", ".claude/skills", ".agents/skills"),
        "cursor": (".cursor/skills", ".agents/skills", ".claude/skills"),
        "vscode": (".copilot/skills",),
        "antigravity-cli": (".gemini/config/skills",),
    },
}


def _scope_index(scope):
    if scope not in ("project", "user"):
        raise ValueError("Scope must be 'project' or 'user'.")
    return 0 if scope == "project" else 1


def base_for(scope, project):
    """Return a canonical, existing installation base directory."""
    if scope == "user":
        return Path.home().resolve()
    base = Path(project).expanduser().resolve()
    if not base.is_dir():
        raise ValueError("Project directory does not exist: " + str(base))
    return base


def safe_path(base, target):
    """Reject traversal and every symlinked component below the trusted base."""
    base = Path(base)
    target = Path(target)
    try:
        relative = target.relative_to(base)
    except ValueError:
        raise ValueError("Refusing path outside installation base: " + str(target))
    if any(part in ("", ".", "..") for part in relative.parts):
        raise ValueError("Refusing unsafe relative path: " + str(relative))
    if base.is_symlink():
        raise ValueError("Refusing symlinked installation base: " + str(base))
    current = base
    for part in relative.parts:
        current = current / part
        if current.is_symlink():
            raise ValueError("Refusing symlinked path component: " + str(current))
    return target


def digest(folder):
    """Return a deterministic SHA-256 digest for a directory tree."""
    folder = Path(folder)
    if folder.is_symlink() or not folder.is_dir():
        raise ValueError("Expected a real skill directory: " + str(folder))
    result = hashlib.sha256()
    for item in sorted(folder.rglob("*"), key=lambda path: path.relative_to(folder).as_posix()):
        if item.is_symlink():
            raise ValueError("Symlinks inside skill packages are not supported: " + str(item))
        mode = item.lstat().st_mode
        relative_name = item.relative_to(folder).as_posix()
        if stat.S_ISDIR(mode):
            result.update(b"D\0" + relative_name.encode("utf-8") + b"\0")
            result.update(str(stat.S_IMODE(mode)).encode("ascii") + b"\0")
            continue
        if not stat.S_ISREG(mode):
            raise ValueError("Unsupported non-regular skill file: " + str(item))
        result.update(b"F\0" + relative_name.encode("utf-8") + b"\0")
        result.update(str(stat.S_IMODE(mode)).encode("ascii") + b"\0")
        with item.open("rb") as stream:
            for chunk in iter(lambda: stream.read(65536), b""):
                result.update(chunk)
    result.update(b"ROOT\0" + str(stat.S_IMODE(folder.lstat().st_mode)).encode("ascii"))
    if not (folder / "SKILL.md").is_file():
        raise ValueError("Skill package is missing SKILL.md: " + str(folder))
    return result.hexdigest()


def discovering_hosts(relative_path, scope):
    """Return every host that discovers a package at this relative path."""
    _scope_index(scope)
    normalised = PurePosixPath(relative_path).as_posix()
    return sorted(
        host for host, paths in DISCOVERY_PATHS[scope].items()
        if normalised in paths
    )


def manifest_file(base):
    return Path(base) / ".owct" / "installer-manifest.json"


def _normalise_manifest_path(value):
    if not isinstance(value, str) or not value or "\\" in value:
        raise ValueError("Manifest contains an invalid managed path.")
    path = PurePosixPath(value)
    if path.is_absolute() or path.as_posix() != value:
        raise ValueError("Manifest paths must be canonical relative POSIX paths.")
    if any(part in ("", ".", "..") for part in path.parts):
        raise ValueError("Manifest path traversal is not allowed.")
    return path


def validate_manifest(data, scope):
    """Validate manifest structure and ensure host/path associations are coherent."""
    _scope_index(scope)
    if not isinstance(data, dict):
        raise ValueError("Installer manifest must contain a JSON object.")
    if data.get("version") != MANIFEST_VERSION or not isinstance(data.get("managed"), list):
        raise ValueError("Invalid or unsupported installer manifest.")
    seen_paths = set()
    for entry in data["managed"]:
        if not isinstance(entry, dict):
            raise ValueError("Installer manifest contains an invalid entry.")
        path = _normalise_manifest_path(entry.get("path"))
        skill = entry.get("skill")
        sha = entry.get("hash")
        hosts = entry.get("hosts")
        if not isinstance(skill, str) or not SKILL_NAME_RE.fullmatch(skill):
            raise ValueError("Installer manifest contains an invalid skill identifier.")
        if path.name != skill:
            raise ValueError("Manifest skill name does not match its managed path.")
        if not isinstance(sha, str) or not SHA256_RE.fullmatch(sha):
            raise ValueError("Installer manifest contains an invalid SHA-256 hash.")
        if not isinstance(hosts, list) or any(not isinstance(host, str) for host in hosts):
            raise ValueError("Installer manifest contains an invalid host list.")
        if len(hosts) != len(set(hosts)):
            raise ValueError("Installer manifest contains duplicate host associations.")
        if any(host not in HOSTS for host in hosts):
            raise ValueError("Installer manifest references an unsupported host.")
        expected_hosts = discovering_hosts(path.as_posix().rsplit("/", 1)[0], scope)
        if not expected_hosts:
            raise ValueError("Manifest path is not a supported discovery destination.")
        if any(host not in expected_hosts for host in hosts):
            raise ValueError("Manifest host association does not match its discovery path.")
        # Older preview manifests recorded only explicitly selected hosts. Upgrade
        # those records to the complete set of known consumers for this directory.
        if hosts:
            entry["hosts"] = expected_hosts
        if path.as_posix() in seen_paths:
            raise ValueError("Installer manifest contains duplicate managed paths.")
        seen_paths.add(path.as_posix())
    return data


def load_manifest(base, scope="project"):
    path = manifest_file(base)
    safe_path(base, path)
    if not path.exists():
        return {"version": MANIFEST_VERSION, "managed": []}
    if not path.is_file():
        raise ValueError("Installer manifest is not a regular file: " + str(path))
    data = json.loads(path.read_text(encoding="utf-8"))
    return validate_manifest(data, scope)


def save_manifest(base, data, scope="project"):
    """Atomically write a validated manifest with owner-only file permissions."""
    validate_manifest(data, scope)
    path = manifest_file(base)
    safe_path(base, path.parent)
    safe_path(base, path)
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    fd, temporary_name = tempfile.mkstemp(
        prefix=".installer-manifest-", suffix=".tmp", dir=str(path.parent)
    )
    temporary = Path(temporary_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
            stream.write(json.dumps(data, indent=2, sort_keys=True) + "\n")
            stream.flush()
            os.fsync(stream.fileno())
        try:
            os.chmod(str(temporary), 0o600)
        except OSError:
            pass
        os.replace(str(temporary), str(path))
    finally:
        try:
            temporary.unlink()
        except FileNotFoundError:
            pass


def skills_for(names):
    if SKILLS.is_symlink() or not SKILLS.is_dir():
        raise ValueError("Canonical skills directory is missing or symlinked: " + str(SKILLS))
    available = {}
    for folder in sorted(SKILLS.iterdir()):
        if folder.is_symlink():
            raise ValueError("Symlink found in canonical skills directory: " + str(folder))
        if folder.is_dir() and (folder / "SKILL.md").is_file():
            if not SKILL_NAME_RE.fullmatch(folder.name):
                raise ValueError("Invalid canonical skill directory name: " + folder.name)
            available[folder.name] = folder
    if not available:
        raise ValueError("No valid skill packages were found.")
    if not names or names == ["all"]:
        return list(available.values())
    if "all" in names:
        raise ValueError("'all' must be used by itself in --skills.")
    missing = sorted(set(names) - set(available))
    if missing:
        raise ValueError("Unknown skill(s): " + ", ".join(missing))
    return [available[name] for name in dict.fromkeys(names)]


def target_root(base, host, scope):
    if host not in HOSTS:
        raise ValueError("Unsupported host: " + str(host))
    return Path(base) / HOSTS[host][_scope_index(scope)]


def list_skills(_args):
    for folder in skills_for(["all"]):
        print(folder.name)
    return 0


def list_hosts(_args):
    print("Agent host targets (documented paths; runtime support is version-dependent):")
    for host, (project, user) in HOSTS.items():
        print("  {0:18} project: {1:22} user: ~/{2}".format(host, project, user))
    print("GitHub CLI is intentionally not an agent-host target.")
    return 0


def _entry_by_path(manifest):
    return {entry["path"]: entry for entry in manifest["managed"]}


def _ensure_directory(path, created_directories):
    missing = []
    current = Path(path)
    while not current.exists():
        missing.append(current)
        current = current.parent
    for directory in reversed(missing):
        directory.mkdir()
        created_directories.append(directory)


def _remove_path(path):
    path = Path(path)
    if path.is_dir() and not path.is_symlink():
        shutil.rmtree(path)
    elif path.exists() or path.is_symlink():
        path.unlink()


def install(args):
    base = base_for(args.scope, args.project)
    manifest = load_manifest(base, args.scope)
    entries = _entry_by_path(manifest)
    selected_hosts = list(dict.fromkeys(args.host))
    sources = skills_for(args.skills)
    plans_by_path = {}

    # Consolidate aliases first so shared destinations are installed only once.
    for host in selected_hosts:
        root = target_root(base, host, args.scope)
        safe_path(base, root)
        for source in sources:
            destination = root / source.name
            relative = destination.relative_to(base).as_posix()
            discovery_directory = PurePosixPath(relative).parent.as_posix()
            if relative not in plans_by_path:
                plans_by_path[relative] = {
                    "path": relative,
                    "destination": destination,
                    "source": source,
                    "source_hash": digest(source),
                    "hosts": set(discovering_hosts(discovery_directory, args.scope)),
                }
            plans_by_path[relative]["hosts"].update(discovering_hosts(discovery_directory, args.scope))

    plans = []
    manifest_changed = False
    for relative in sorted(plans_by_path):
        plan = plans_by_path[relative]
        destination = plan["destination"]
        safe_path(base, destination)
        backup = destination.with_name(destination.name + ".owct-backup")
        safe_path(base, backup)
        current = entries.get(relative)
        plan["backup"] = backup
        plan["entry"] = current

        if destination.exists():
            if not destination.is_dir():
                if not args.overwrite:
                    plan["action"] = "skipped-existing-file"
                else:
                    if backup.exists() or backup.is_symlink():
                        raise ValueError("Backup already exists; refusing to overwrite: " + str(backup))
                    plan["action"] = "replace"
            else:
                current_hash = digest(destination)
                if current_hash == plan["source_hash"]:
                    plan["action"] = "already-current" if current else "unmanaged-current"
                    if current:
                        new_hosts = sorted(set(current["hosts"]) | plan["hosts"])
                        if current["hash"] != plan["source_hash"] or current["hosts"] != new_hosts:
                            current["hash"] = plan["source_hash"]
                            current["hosts"] = new_hosts
                            manifest_changed = True
                elif args.overwrite:
                    if backup.exists() or backup.is_symlink():
                        raise ValueError("Backup already exists; refusing to overwrite: " + str(backup))
                    plan["action"] = "replace"
                else:
                    plan["action"] = "skipped-existing"
        else:
            plan["action"] = "install"

        if plan["action"] in ("install", "replace"):
            safe_path(base, destination.parent)
        plans.append(plan)

    if args.dry_run:
        for plan in plans:
            print("{0:22} {1} ({2})".format(
                plan["action"], plan["path"], ", ".join(sorted(plan["hosts"]))
            ))
        print("Dry run: no directories, skill files, backups, or manifest entries were changed.")
        return 0

    writes = [p for p in plans if p["action"] in ("install", "replace")]
    stages = []
    created_directories = []
    completed = []
    try:
        # Stage every new package before replacing any existing destination.
        for plan in writes:
            parent = plan["destination"].parent
            safe_path(base, parent)
            _ensure_directory(parent, created_directories)
            stage_root = Path(tempfile.mkdtemp(prefix=".owct-stage-", dir=str(parent)))
            staged_package = stage_root / plan["source"].name
            try:
                shutil.copytree(plan["source"], staged_package)
                if digest(staged_package) != plan["source_hash"]:
                    raise ValueError("Staged skill verification failed: " + plan["source"].name)
            except Exception:
                shutil.rmtree(stage_root, ignore_errors=True)
                raise
            stages.append((plan, stage_root, staged_package))

        for plan, stage_root, staged_package in stages:
            destination = plan["destination"]
            backup = plan["backup"]
            had_backup = plan["action"] == "replace"
            if had_backup:
                os.replace(str(destination), str(backup))
            try:
                os.replace(str(staged_package), str(destination))
            except Exception:
                if had_backup and backup.exists():
                    os.replace(str(backup), str(destination))
                raise
            completed.append((destination, backup if had_backup else None, stage_root))

        for plan in plans:
            if plan["action"] in ("install", "replace", "already-current"):
                current = entries.get(plan["path"])
                if current is None:
                    current = {
                        "path": plan["path"],
                        "skill": plan["source"].name,
                        "hash": plan["source_hash"],
                        "hosts": sorted(plan["hosts"]),
                    }
                    manifest["managed"].append(current)
                    entries[plan["path"]] = current
                    manifest_changed = True
                else:
                    new_hosts = sorted(set(current["hosts"]) | plan["hosts"])
                    if current["hash"] != plan["source_hash"] or current["hosts"] != new_hosts:
                        current["hash"] = plan["source_hash"]
                        current["hosts"] = new_hosts
                        manifest_changed = True

        if writes or manifest_changed:
            save_manifest(base, manifest, args.scope)

    except Exception:
        # Roll back this installation attempt. Backups are kept only after success.
        for destination, backup, _stage_root in reversed(completed):
            try:
                _remove_path(destination)
                if backup and backup.exists():
                    os.replace(str(backup), str(destination))
            except OSError:
                pass
        for _plan, _stage_root, _staged in stages:
            shutil.rmtree(_stage_root, ignore_errors=True)
        for directory in reversed(created_directories):
            try:
                directory.rmdir()
            except OSError:
                pass
        raise

    for _plan, stage_root, _staged in stages:
        shutil.rmtree(stage_root, ignore_errors=True)

    for plan in plans:
        print("{0:22} {1} ({2})".format(
            plan["action"], plan["path"], ", ".join(sorted(plan["hosts"]))
        ))
        if plan["action"] == "replace":
            print("  Backup preserved at: " + str(plan["backup"]))
    return 0


def verify(args):
    base = base_for(args.scope, args.project)
    manifest = load_manifest(base, args.scope)
    selected_hosts = set(args.host or [])
    failed = False
    checked = 0
    for entry in manifest["managed"]:
        if selected_hosts and not selected_hosts.intersection(entry["hosts"]):
            continue
        path = base / PurePosixPath(entry["path"])
        safe_path(base, path)
        checked += 1
        if not path.exists():
            print("MISSING   " + entry["path"])
            failed = True
        elif not path.is_dir():
            print("MODIFIED  " + entry["path"] + " (not a directory)")
            failed = True
        else:
            try:
                current_hash = digest(path)
            except (OSError, ValueError):
                current_hash = None
            if current_hash != entry["hash"]:
                print("MODIFIED  " + entry["path"])
                failed = True
            else:
                print("OK        " + entry["path"])
    if checked == 0:
        print("No managed skills found for this scope and host selection.")
    return 1 if failed else 0


def uninstall(args):
    base = base_for(args.scope, args.project)
    manifest = load_manifest(base, args.scope)
    requested = set(args.host or [])
    kept = []
    actions = []

    for entry in manifest["managed"]:
        existing_hosts = set(entry["hosts"])
        if not existing_hosts:
            # A modified package becomes an orphaned record. Do not delete it
            # during a broad uninstall even if its content is later restored;
            # an explicit reinstall can re-adopt it.
            kept.append(entry)
            actions.append(("protected-orphan", entry["path"]))
            continue
        if requested and not existing_hosts.intersection(requested):
            kept.append(entry)
            continue
        if requested and not existing_hosts.issubset(requested):
            # A shared directory remains discoverable by every consumer until
            # every documented consumer is included in the same uninstall request.
            kept.append(entry)
            actions.append(("retained-shared", entry["path"]))
            continue

        path = base / PurePosixPath(entry["path"])
        safe_path(base, path)
        if not path.exists():
            actions.append(("already-missing", entry["path"]))
            continue
        if not path.is_dir():
            entry["hosts"] = []
            kept.append(entry)
            actions.append(("protected-modified", entry["path"]))
            continue
        try:
            unchanged = digest(path) == entry["hash"]
        except (OSError, ValueError):
            unchanged = False
        if not unchanged:
            # Keep an orphaned ownership record so a later verify/uninstall can
            # report or safely clean it after the user reviews the modification.
            entry["hosts"] = []
            kept.append(entry)
            actions.append(("protected-modified", entry["path"]))
        else:
            actions.append(("remove", entry["path"]))

    for action, relative in actions:
        print("{0:22} {1}".format(action, relative))
    if args.dry_run:
        print("Dry run: no installed directories or manifest entries were changed.")
        return 0

    # Stage removals beside each package so the operation can be rolled back
    # if another move or the atomic manifest update fails.
    staged_removals = []
    try:
        for action, relative in actions:
            if action != "remove":
                continue
            path = base / PurePosixPath(relative)
            safe_path(base, path)
            stage_root = Path(tempfile.mkdtemp(
                prefix=".owct-uninstall-", dir=str(path.parent)
            ))
            staged_path = stage_root / path.name
            try:
                os.replace(str(path), str(staged_path))
            except Exception:
                shutil.rmtree(stage_root, ignore_errors=True)
                raise
            staged_removals.append((path, staged_path, stage_root))

        manifest["managed"] = kept
        save_manifest(base, manifest, args.scope)
    except Exception:
        for original_path, staged_path, stage_root in reversed(staged_removals):
            try:
                if staged_path.exists() and not original_path.exists():
                    os.replace(str(staged_path), str(original_path))
            except OSError:
                pass
            shutil.rmtree(stage_root, ignore_errors=True)
        raise

    # Ownership metadata is now committed. Remove hidden staged packages only
    # after that succeeds; a cleanup failure cannot make the manifest stale.
    for _original_path, _staged_path, stage_root in staged_removals:
        shutil.rmtree(stage_root, ignore_errors=True)
    return 0


def build_parser():
    parser = argparse.ArgumentParser(
        description="Install, verify, and safely remove Open WebCraft Toolkit skills."
    )
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list", help="List canonical skill packages.").set_defaults(func=list_skills)
    sub.add_parser("hosts", help="List supported agent host destinations.").set_defaults(func=list_hosts)

    for command in ("install", "verify", "uninstall"):
        subparser = sub.add_parser(command)
        subparser.add_argument("--scope", choices=("project", "user"), default="project")
        subparser.add_argument("--project", type=Path, default=Path.cwd(),
                               help="Existing project directory (project scope only).")
        subparser.add_argument("--dry-run", action="store_true",
                               help="Preview changes without writing files or the manifest.")
        if command == "install":
            subparser.add_argument("--host", nargs="+", choices=tuple(HOSTS), required=True)
            subparser.add_argument("--skills", nargs="+", default=["all"],
                                   help="One or more skill IDs, or 'all'.")
            subparser.add_argument("--overwrite", action="store_true",
                                   help="Replace differing folders after preserving a backup.")
            subparser.set_defaults(func=install)
        elif command == "verify":
            subparser.add_argument("--host", nargs="+", choices=tuple(HOSTS),
                                   help="Optionally verify only selected host associations.")
            subparser.set_defaults(func=verify)
        else:
            subparser.add_argument("--host", nargs="+", choices=tuple(HOSTS),
                                   help="Remove only these host associations; omit to remove all.")
            subparser.set_defaults(func=uninstall)
    return parser


def main():
    try:
        args = build_parser().parse_args()
        return args.func(args)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print("ERROR: " + str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
