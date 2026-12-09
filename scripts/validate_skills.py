#!/usr/bin/env python3
"""Validate canonical Agent Skill packages using only the Python standard library."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
KEY_RE = re.compile(r"^[A-Za-z][A-Za-z0-9_-]*$")
FIELD_RE = re.compile(r"^([A-Za-z][A-Za-z0-9_-]*):[ \t]*(.*)$")
MIN_SKILL_BYTES = 250
MAX_NAME_LENGTH = 64
MAX_DESCRIPTION_LENGTH = 1024


def parse_frontmatter(text):
    """Parse the deliberately small, single-line scalar YAML subset used here."""
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        raise ValueError("missing YAML frontmatter opening delimiter")
    closing = None
    for index in range(1, len(lines)):
        if lines[index] == "---":
            closing = index
            break
    if closing is None:
        raise ValueError("missing YAML frontmatter closing delimiter")
    fields = {}
    for number, line in enumerate(lines[1:closing], start=2):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        match = FIELD_RE.fullmatch(line)
        if not match:
            raise ValueError("unsupported frontmatter syntax on line {}".format(number))
        key, value = match.groups()
        if not KEY_RE.fullmatch(key):
            raise ValueError("invalid frontmatter key on line {}".format(number))
        if key in fields:
            raise ValueError("duplicate frontmatter key {!r}".format(key))
        value = value.strip()
        if value.startswith('"') and value.endswith('"') and len(value) >= 2:
            value = value[1:-1]
        elif value.startswith("'") and value.endswith("'") and len(value) >= 2:
            value = value[1:-1]
        if not value:
            raise ValueError("frontmatter field {!r} must not be empty".format(key))
        fields[key] = value
    return fields, "\n".join(lines[closing + 1:]).strip()


def validate_skill(folder):
    errors = []
    if folder.is_symlink():
        return ["skill directory must not be a symlink"]
    if not NAME_RE.fullmatch(folder.name):
        errors.append("folder name must be lowercase kebab-case")
    path = folder / "SKILL.md"
    if path.is_symlink():
        return errors + ["SKILL.md must not be a symlink"]
    if not path.is_file():
        return errors + ["missing SKILL.md"]
    for item in folder.rglob("*"):
        if item.is_symlink():
            errors.append("{}: skill package contains a symlink".format(item.relative_to(folder)))
        elif not (item.is_dir() or item.is_file()):
            errors.append("{}: skill package contains a non-regular filesystem entry".format(item.relative_to(folder)))
    try:
        content = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        return errors + ["cannot read SKILL.md as UTF-8: {}".format(exc)]
    if len(content.encode("utf-8")) < MIN_SKILL_BYTES:
        errors.append("skill instructions appear too short (minimum {} bytes)".format(MIN_SKILL_BYTES))
    try:
        fields, body = parse_frontmatter(content)
    except ValueError as exc:
        return errors + [str(exc)]
    name = fields.get("name")
    description = fields.get("description")
    if name is None:
        errors.append("missing required frontmatter field 'name'")
    else:
        if not NAME_RE.fullmatch(name):
            errors.append("frontmatter name must be lowercase kebab-case")
        if len(name) > MAX_NAME_LENGTH:
            errors.append("frontmatter name exceeds {} characters".format(MAX_NAME_LENGTH))
        if name != folder.name:
            errors.append("frontmatter name does not match folder name")
    if description is None:
        errors.append("missing required frontmatter field 'description'")
    else:
        if len(description) > MAX_DESCRIPTION_LENGTH:
            errors.append("frontmatter description exceeds {} characters".format(MAX_DESCRIPTION_LENGTH))
        if "\n" in description:
            errors.append("frontmatter description must be a single-line string")
    if not body:
        errors.append("skill body is empty")
    elif not re.search(r"(?m)^#\s+\S", body):
        errors.append("skill body must include a level-one Markdown heading")
    return errors


def main():
    errors = []
    if SKILLS.is_symlink() or not SKILLS.is_dir():
        print("ERROR: skills/ directory is missing or symlinked")
        return 1
    skill_dirs = sorted(SKILLS.iterdir(), key=lambda path: path.name)
    if not skill_dirs:
        errors.append("No skill directories found.")
    seen_names = set()
    checked = 0
    for folder in skill_dirs:
        # The catalog belongs beside the skill folders but is not a skill package.
        if folder.name == "README.md" and folder.is_file() and not folder.is_symlink():
            continue
        if not folder.is_dir() and not folder.is_symlink():
            errors.append("{}: unexpected non-directory entry".format(folder))
            continue
        if folder.name in seen_names:
            errors.append("{}: duplicate skill folder name".format(folder))
        seen_names.add(folder.name)
        checked += 1
        for error in validate_skill(folder):
            errors.append("{}: {}".format(folder, error))
    if errors:
        print("Skill validation FAILED:")
        for item in errors:
            print("- {}".format(item))
        return 1
    print("Skill validation passed: {} skill(s) checked.".format(checked))
    return 0


if __name__ == "__main__":
    sys.exit(main())
