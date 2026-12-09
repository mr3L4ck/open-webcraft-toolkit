#!/usr/bin/env python3
"""Validate basic Agent Skill folder and frontmatter conventions. Standard library only."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

def main():
    errors = []
    if not SKILLS.is_dir():
        print("ERROR: skills/ directory is missing")
        return 1
    skill_dirs = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    if not skill_dirs:
        errors.append("No skill directories found.")
    for folder in skill_dirs:
        path = folder / "SKILL.md"
        if not NAME_RE.fullmatch(folder.name):
            errors.append(f"{folder}: folder name must be lowercase kebab-case")
        if not path.is_file():
            errors.append(f"{folder}: missing SKILL.md")
            continue
        content = path.read_text(encoding="utf-8")
        if not content.startswith("---\n"):
            errors.append(f"{path}: missing YAML frontmatter opening")
            continue
        parts = content.split("---", 2)
        if len(parts) < 3:
            errors.append(f"{path}: missing YAML frontmatter closing")
            continue
        front = parts[1]
        name = re.search(r"(?m)^name:\s*([a-z0-9-]+)\s*$", front)
        desc = re.search(r"(?m)^description:\s*(.+)$", front)
        if not name:
            errors.append(f"{path}: missing/invalid name field")
        elif name.group(1) != folder.name:
            errors.append(f"{path}: frontmatter name does not match folder")
        if not desc:
            errors.append(f"{path}: missing description field")
        if len(content.strip()) < 250:
            errors.append(f"{path}: skill instructions appear too short")
    if errors:
        print("Skill validation FAILED:")
        for item in errors:
            print(f"- {item}")
        return 1
    print(f"Skill validation passed: {len(skill_dirs)} skill(s) checked.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
