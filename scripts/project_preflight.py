#!/usr/bin/env python3
"""Read-only, local project preflight. Does not execute project code or access network."""
from pathlib import Path
import argparse
import json

INDICATORS = {
    "package.json": "JavaScript/TypeScript project indicator",
    "pnpm-lock.yaml": "pnpm lockfile",
    "yarn.lock": "Yarn lockfile",
    "package-lock.json": "npm lockfile",
    "pyproject.toml": "Python project indicator",
    "requirements.txt": "Python requirements file",
    "Cargo.toml": "Rust project indicator",
    "go.mod": "Go project indicator",
    "Gemfile": "Ruby project indicator",
    "composer.json": "PHP project indicator",
    "Dockerfile": "Container build file",
    "docker-compose.yml": "Docker Compose file",
    "compose.yaml": "Compose file",
    ".github/workflows": "GitHub Actions workflows",
    "supabase": "Supabase directory",
    "prisma": "Prisma directory",
}
SENSITIVE_NAMES = {".env", ".env.local", ".env.production", "id_rsa", "id_ed25519"}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="Path to local project directory")
    args = parser.parse_args()
    root = args.project.expanduser().resolve()
    if not root.is_dir():
        parser.error(f"not a directory: {root}")

    print(f"# Read-only project preflight\n\nProject: `{root}`\n")
    print("## Detected indicators")
    found = []
    for rel, label in INDICATORS.items():
        if (root / rel).exists():
            found.append(f"- {label}: `{rel}`")
    print("\n".join(found) if found else "- No common stack indicators found.")

    print("\n## Top-level entries")
    for child in sorted(root.iterdir(), key=lambda p: (not p.is_dir(), p.name.lower()))[:60]:
        suffix = "/" if child.is_dir() else ""
        print(f"- `{child.name}{suffix}`")

    print("\n## Sensitive-file names (values are never read)")
    sensitive = []
    for name in SENSITIVE_NAMES:
        if (root / name).exists():
            sensitive.append(f"- `{name}` exists; review whether it is excluded from version control.")
    print("\n".join(sensitive) if sensitive else "- No common top-level sensitive filenames detected.")

    print("\n## Limitations")
    print("- This is a basic filesystem inventory, not a security scan.")
    print("- It does not inspect file contents, run tests, install dependencies, or contact a network.")
    print("- Absence of a detected indicator does not prove the project lacks that technology.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
