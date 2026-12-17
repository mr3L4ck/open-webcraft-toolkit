#!/usr/bin/env python3
"""Validate schema and per-skill coverage of provider-neutral evaluation scenarios."""
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
EVALS_FILE = ROOT / "evals" / "cases.json"
CASE_ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
REQUIRED_KINDS = {"positive", "boundary"}


def validate_eval_data(data, skill_ids):
    errors = []
    if not isinstance(data, dict):
        return ["evaluation file must contain a JSON object"]
    if data.get("schema_version") != 1:
        errors.append("unsupported evaluation schema_version (expected 1)")
    cases = data.get("cases")
    if not isinstance(cases, list):
        return errors + ["evaluation 'cases' must be a list"]
    known_skills = set(skill_ids)
    seen_ids = set()
    coverage = {skill: set() for skill in known_skills}
    for index, case in enumerate(cases):
        prefix = "case[{}]".format(index)
        if not isinstance(case, dict):
            errors.append("{} must be an object".format(prefix))
            continue
        case_id = case.get("id")
        if not isinstance(case_id, str) or not CASE_ID_RE.fullmatch(case_id):
            errors.append("{} has an invalid kebab-case id".format(prefix))
        elif case_id in seen_ids:
            errors.append("{} duplicates case id {!r}".format(prefix, case_id))
        else:
            seen_ids.add(case_id)
        skill = case.get("skill")
        if not isinstance(skill, str) or skill not in known_skills:
            errors.append("{} references an unknown skill".format(prefix))
        else:
            kind = case.get("kind")
            if isinstance(kind, str) and kind in REQUIRED_KINDS:
                coverage[skill].add(kind)
            else:
                errors.append("{} kind must be 'positive' or 'boundary'".format(prefix))
        prompt = case.get("prompt")
        if not isinstance(prompt, str) or not prompt.strip():
            errors.append("{} requires a non-empty prompt".format(prefix))
        for field in ("must_include", "must_not"):
            values = case.get(field)
            if (not isinstance(values, list) or not values
                    or any(not isinstance(value, str) or not value.strip() for value in values)):
                errors.append("{} requires a non-empty string list for {}".format(prefix, field))
    for skill, kinds in sorted(coverage.items()):
        missing = REQUIRED_KINDS - kinds
        if missing:
            errors.append("{} is missing evaluation kinds: {}".format(skill, ", ".join(sorted(missing))))
    return errors


def main():
    if SKILLS.is_symlink() or not SKILLS.is_dir():
        print("ERROR: skills/ directory is missing or symlinked", file=sys.stderr)
        return 1
    skill_ids = [
        path.name for path in SKILLS.iterdir()
        if path.is_dir() and not path.is_symlink() and (path / "SKILL.md").is_file()
    ]
    try:
        data = json.loads(EVALS_FILE.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        print("ERROR: cannot read evaluation scenarios: {}".format(exc), file=sys.stderr)
        return 1
    errors = validate_eval_data(data, skill_ids)
    if errors:
        print("Skill evaluation fixture validation FAILED:")
        for error in errors:
            print("- {}".format(error))
        return 1
    print("Skill evaluation fixture validation passed: {} scenario(s) across {} skill(s).".format(
        len(data["cases"]), len(skill_ids)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
