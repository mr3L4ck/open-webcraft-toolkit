# Skill authoring standard

Every canonical skill must be independently usable, evidence-first, safe by default, and clear about its output.

## Frontmatter

The validator supports these portable string fields:

- `name` (required): lowercase kebab-case identifier, 1-64 characters, matching the folder.
- `description` (required): non-empty, maximum 1024 characters; state capability and usage trigger.
- `license`, `compatibility`, and `allowed-tools` (optional strings).
- `metadata` (optional): an indented map of string keys to string values.

The parser supports a conservative YAML subset without third-party dependencies. Use simple scalars and a nested metadata map. Quote numeric-looking metadata values. Unsupported YAML structures and host-specific frontmatter should not be placed in canonical skills.

## Required sections

Every `SKILL.md` includes Mission, When to use, Required workflow, Safety and quality rules, Deliverables, Inputs and assumptions, Output contract, Acceptance criteria, and Worked example. These headings are checked by `scripts/validate_skills.py`.

## Quality guidance

- State when to use the skill and when a neighboring skill is more appropriate.
- Give concrete inspection, decision, and verification steps.
- Explain production, destructive, externally visible, privacy-sensitive, and paid actions requiring approval.
- Define observable outputs and acceptance criteria.
- Include a realistic example with expected result, not only a sample prompt.
- Cite current sources when behavior, pricing, standards, or law may change.
- Label assumptions and unknowns rather than inventing project context.

## Evaluation

Every skill has positive and boundary scenarios in `evals/cases.json`. Static fixture validation checks coverage only; run scenarios in real hosts before making runtime compatibility claims.
