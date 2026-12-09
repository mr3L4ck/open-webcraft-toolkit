#!/usr/bin/env python3
"""Safely install and manage Open WebCraft Toolkit skills for supported agent hosts."""
import argparse
import hashlib
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
HOSTS = {
    "codex": (".agents/skills", ".agents/skills"),
    "claude-code": (".claude/skills", ".claude/skills"),
    "opencode": (".opencode/skills", ".config/opencode/skills"),
    "cursor": (".cursor/skills", ".cursor/skills"),
    "vscode": (".github/skills", ".copilot/skills"),
    "antigravity-cli": (".agents/skills", ".gemini/config/skills"),
}


def digest(folder):
    result = hashlib.sha256()
    for item in sorted(folder.rglob("*")):
        if item.is_symlink():
            raise ValueError("Symlinks inside skill packages are not supported.")
        if item.is_file():
            result.update(item.relative_to(folder).as_posix().encode("utf-8") + b"\0")
            with item.open("rb") as stream:
                for chunk in iter(lambda: stream.read(65536), b""):
                    result.update(chunk)
    return result.hexdigest()


def base_for(scope, project):
    if scope == "user":
        return Path.home().resolve()
    base = project.expanduser().resolve()
    if not base.is_dir():
        raise ValueError("Project directory does not exist: " + str(base))
    return base


def safe_path(base, target):
    current = base
    for part in target.relative_to(base).parts:
        current = current / part
        if current.is_symlink():
            raise ValueError("Refusing to use symlinked path: " + str(current))


def manifest_file(base):
    return base / ".owct" / "installer-manifest.json"


def load_manifest(base):
    path = manifest_file(base)
    if not path.exists():
        return {"version": 1, "managed": []}
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("version") != 1 or not isinstance(data.get("managed"), list):
        raise ValueError("Invalid or unsupported installer manifest.")
    return data


def save_manifest(base, data):
    path = manifest_file(base)
    safe_path(base, path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temp.replace(path)


def skills_for(names):
    available = {p.name: p for p in sorted(SKILLS.iterdir())
                 if p.is_dir() and (p / "SKILL.md").is_file()}
    if not names or names == ["all"]:
        return list(available.values())
    missing = [name for name in names if name not in available]
    if missing:
        raise ValueError("Unknown skill(s): " + ", ".join(missing))
    return [available[name] for name in names]


def target_root(base, host, scope):
    return base / HOSTS[host][0 if scope == "project" else 1]


def list_skills(_):
    for folder in sorted(SKILLS.iterdir()):
        if folder.is_dir() and (folder / "SKILL.md").is_file():
            print(folder.name)
    return 0


def list_hosts(_):
    for host, (project, user) in HOSTS.items():
        print(f"{host:18} project: {project:22} user: ~/{user}")
    print("Paths are documented conventions; check host documentation for version changes.")
    return 0


def install(args):
    base = base_for(args.scope, args.project)
    manifest = load_manifest(base)
    actions = []
    for host in args.host:
        root = target_root(base, host, args.scope)
        safe_path(base, root)
        for source in skills_for(args.skills):
            dest = root / source.name
            safe_path(base, dest)
            source_hash = digest(source)
            rel = dest.relative_to(base).as_posix()
            entry = next((e for e in manifest["managed"] if e["path"] == rel), None)
            if dest.exists():
                if dest.is_symlink():
                    raise ValueError("Refusing to replace symlink: " + str(dest))
                if digest(dest) == source_hash:
                    actions.append(("already-current", host, source.name, dest))
                    if entry and host not in entry["hosts"]:
                        entry["hosts"].append(host)
                    continue
                if not args.overwrite:
                    actions.append(("skipped-existing", host, source.name, dest))
                    continue
            actions.append(("install", host, source.name, dest))
            if args.dry_run:
                continue
            if dest.exists():
                backup = dest.with_name(dest.name + ".owct-backup")
                if backup.exists():
                    raise ValueError("Backup already exists; refusing to overwrite: " + str(backup))
                shutil.move(str(dest), str(backup))
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(source, dest)
            if entry:
                entry["hash"] = source_hash
                entry["hosts"] = sorted(set(entry["hosts"] + [host]))
            else:
                manifest["managed"].append({
                    "path": rel, "skill": source.name, "hash": source_hash, "hosts": [host]
                })
    for action, host, skill, dest in actions:
        print(f"{action:16} {host:18} {skill} -> {dest}")
    if args.dry_run:
        print("Dry run: no files or manifest were changed.")
    elif actions:
        save_manifest(base, manifest)
    return 0


def verify(args):
    base = base_for(args.scope, args.project)
    manifest = load_manifest(base)
    failed = False
    for entry in manifest["managed"]:
        path = base / entry["path"]
        safe_path(base, path)
        if not path.exists():
            print("MISSING  " + entry["path"])
            failed = True
        elif path.is_symlink() or digest(path) != entry["hash"]:
            print("MODIFIED " + entry["path"])
            failed = True
        else:
            print("OK       " + entry["path"])
    if not manifest["managed"]:
        print("No managed skills recorded for this scope.")
    return 1 if failed else 0


def uninstall(args):
    base = base_for(args.scope, args.project)
    manifest = load_manifest(base)
    kept, actions = [], []
    for entry in manifest["managed"]:
        hosts = [h for h in entry["hosts"] if args.host and h not in args.host] if args.host else []
        path = base / entry["path"]
        safe_path(base, path)
        if hosts:
            entry["hosts"] = hosts
            kept.append(entry)
        elif not path.exists():
            actions.append(("already-missing", path))
        elif path.is_symlink() or digest(path) != entry["hash"]:
            print("PROTECTED  modified content left untouched: " + str(path))
            kept.append(entry)
        else:
            actions.append(("remove", path))
            if not args.dry_run:
                shutil.rmtree(path)
    for action, path in actions:
        print(f"{action:14} {path}")
    if args.dry_run:
        print("Dry run: no files or manifest were changed.")
    else:
        manifest["managed"] = kept
        save_manifest(base, manifest)
    return 0


def build_parser():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list").set_defaults(func=list_skills)
    sub.add_parser("hosts").set_defaults(func=list_hosts)
    for command in ("install", "verify", "uninstall"):
        p = sub.add_parser(command)
        p.add_argument("--scope", choices=("project", "user"), default="project")
        p.add_argument("--project", type=Path, default=Path.cwd())
        p.add_argument("--dry-run", action="store_true")
        if command == "install":
            p.add_argument("--host", nargs="+", choices=tuple(HOSTS), required=True)
            p.add_argument("--skills", nargs="+", default=["all"])
            p.add_argument("--overwrite", action="store_true")
            p.set_defaults(func=install)
        elif command == "uninstall":
            p.add_argument("--host", nargs="+", choices=tuple(HOSTS))
            p.set_defaults(func=uninstall)
        else:
            p.set_defaults(func=verify)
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
