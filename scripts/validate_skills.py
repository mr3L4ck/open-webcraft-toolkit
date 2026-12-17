#!/usr/bin/env python3
"""Validate portable Agent Skill packages and the toolkit authoring contract.

The parser intentionally supports a conservative YAML subset without third-party
dependencies. See docs/skill-authoring.md for supported fields and syntax.
"""
import json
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
MAX_COMPATIBILITY_LENGTH = 500
ALLOWED_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
REQUIRED_SECTIONS = (
    "mission", "when to use", "required workflow", "safety and quality rules",
    "deliverables", "inputs and assumptions", "output contract",
    "acceptance criteria", "worked example",
)


def _parse_string_scalar(raw, line_number):
    value = raw.strip()
    if not value:
        raise ValueError("frontmatter values must not be empty")
    if value.startswith('"'):
        if len(value) < 2 or not value.endswith('"'):
            raise ValueError("malformed double-quoted scalar on line {}".format(line_number))
        try:
            parsed = json.loads(value)
        except json.JSONDecodeError as exc:
            raise ValueError("malformed double-quoted scalar on line {}: {}".format(line_number, exc))
        if not isinstance(parsed, str):
            raise ValueError("frontmatter values must be strings")
        return parsed
    if value.startswith("'"):
        if len(value) < 2 or not value.endswith("'"):
            raise ValueError("malformed single-quoted scalar on line {}".format(line_number))
        parsed = value[1:-1].replace("''", "'")
        if "'" in parsed:
            raise ValueError("malformed single-quoted scalar on line {}".format(line_number))
        return parsed
    if value.endswith(('"', "'")):
        raise ValueError("malformed quoted scalar on line {}".format(line_number))
    if " #" in value:
        value = value.split(" #", 1)[0].rstrip()
    if not value:
        raise ValueError("frontmatter values must not be empty")
    if value.lower() in {"true", "false", "null", "~"}:
        raise ValueError("frontmatter values must be strings, not YAML booleans/null")
    if re.fullmatch(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)", value):
        raise ValueError("frontmatter values must be strings, not YAML numbers")
    if value.startswith(("[", "{", "|", ">", "&", "*", "!")):
        raise ValueError("unsupported YAML scalar syntax on line {}".format(line_number))
    return value


def parse_frontmatter(text):
    """Parse top-level string fields and the optional nested metadata string map."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("missing YAML frontmatter opening delimiter")
    closing = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if closing is None:
        raise ValueError("missing YAML frontmatter closing delimiter")
    fields = {}
    metadata_mode = False
    for number, line in enumerate(lines[1:closing], start=2):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        indent = len(line) - len(line.lstrip(" "))
        if "\t" in line[:len(line) - len(line.lstrip())]:
            raise ValueError("tabs are not supported for frontmatter indentation on line {}".format(number))
        candidate = line if indent == 0 else line[2:] if indent == 2 else ""
        match = FIELD_RE.fullmatch(candidate)
        if indent == 0:
            metadata_mode = False
            if not match:
                raise ValueError("unsupported frontmatter syntax on line {}".format(number))
            key, raw_value = match.groups()
            if key not in ALLOWED_FIELDS:
                raise ValueError("unsupported frontmatter field {!r}".format(key))
            if key in fields:
                raise ValueError("duplicate frontmatter key {!r}".format(key))
            if key == "metadata":
                if raw_value.strip():
                    raise ValueError("metadata must use an indented key/value map")
                fields[key] = {}
                metadata_mode = True
            else:
                fields[key] = _parse_string_scalar(raw_value, number)
        elif indent == 2 and metadata_mode and match:
            key, raw_value = match.groups()
            if not KEY_RE.fullmatch(key):
                raise ValueError("invalid metadata key on line {}".format(number))
            if key in fields["metadata"]:
                raise ValueError("duplicate metadata key {!r}".format(key))
            fields["metadata"][key] = _parse_string_scalar(raw_value, number)
        else:
            raise ValueError("unsupported frontmatter indentation on line {}".format(number))
    return fields, "\n".join(lines[closing + 1:]).strip()


def validate_skill(folder):
    errors = []
    if folder.is_symlink():
        return ["skill directory must not be a symlink"]
    if not NAME_RE.fullmatch(folder.name):
        errors.append("folder name must be lowercase kebab-case without consecutive hyphens")
    path = folder / "SKILL.md"
    if path.is_symlink():
        return errors + ["SKILL.md must not be a symlink"]
    if not path.is_file():
        return errors + ["missing SKILL.md"]
    for item in folder.rglob("*"):
        if item.is_symlink():
            errors.append("{}: skill package contains a symlink".format(item.relative_to(folder)))
        elif not (item.is_dir() or item.is_file()):
            errors.append("{}: skill package contains a non-regular filesystem entry".format(
                item.relative_to(folder)))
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
    if not isinstance(name, str):
        errors.append("missing or invalid required frontmatter field 'name'")
    else:
        if not NAME_RE.fullmatch(name):
            errors.append("frontmatter name must be lowercase kebab-case without consecutive hyphens")
        if len(name) > MAX_NAME_LENGTH:
            errors.append("frontmatter name exceeds {} characters".format(MAX_NAME_LENGTH))
        if name != folder.name:
            errors.append("frontmatter name does not match folder name")
    if not isinstance(description, str):
        errors.append("missing or invalid required frontmatter field 'description'")
    else:
        if len(description) > MAX_DESCRIPTION_LENGTH:
            errors.append("frontmatter description exceeds {} characters".format(MAX_DESCRIPTION_LENGTH))
    compatibility = fields.get("compatibility")
    if compatibility is not None and len(compatibility) > MAX_COMPATIBILITY_LENGTH:
        errors.append("frontmatter compatibility exceeds {} characters".format(MAX_COMPATIBILITY_LENGTH))
    metadata = fields.get("metadata")
    if metadata is not None and not metadata:
        errors.append("frontmatter metadata must contain at least one string key/value pair")
    if not body:
        errors.append("skill body is empty")
        return errors
    if not re.search(r"(?m)^#\s+\S", body):
        errors.append("skill body must include a level-one Markdown heading")
    headings = {item.strip().casefold() for item in re.findall(r"(?m)^##\s+(.+?)\s*$", body)}
    for section in REQUIRED_SECTIONS:
        if section not in headings:
            errors.append("missing required toolkit section: {}".format(section.title()))
    return errors


def main():
    if SKILLS.is_symlink() or not SKILLS.is_dir():
        print("ERROR: skills/ directory is missing or symlinked")
        return 1
    errors = []
    entries = sorted(SKILLS.iterdir(), key=lambda item: item.name)
    if not entries:
        errors.append("No skill directories found.")
    seen_names = set()
    checked = 0
    for folder in entries:
        if folder.name == "README.md" and folder.is_file() and not folder.is_symlink():
            continue
        if not folder.is_dir() and not folder.is_symlink():
            errors.append("{}: unexpected non-directory entry".format(folder))
            continue
        if folder.name in seen_names:
            errors.append("{}: duplicate skill folder name".format(folder))
        seen_names.add(folder.name)
        checked += 1
        errors.extend("{}: {}".format(folder, error) for error in validate_skill(folder))
    if errors:
        print("Skill validation FAILED:")
        for error in errors:
            print("- {}".format(error))
        return 1
    print("Skill validation passed: {} skill(s) checked.".format(checked))
    return 0


if __name__ == "__main__":
    sys.exit(main())
