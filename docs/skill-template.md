# New skill starter template

Use this template when proposing a new canonical skill. Copy it into a new folder named with a lowercase kebab-case ID, then replace every placeholder. Keep the required headings so the repository validator can check it.

```markdown
---
name: example-skill
description: Explain what this skill does and when an agent should use it.
license: MIT
---

# Example Skill

## Mission
[Describe the outcome this skill is responsible for.]

## When to use
[Give clear triggers and explain when not to use it.]

## Required workflow
1. [Inspect relevant evidence.]
2. [Analyze and decide.]
3. [Produce the requested deliverable.]
4. [Verify the result.]

## Safety and quality rules
- Separate verified facts, assumptions, and recommendations.
- Ask before destructive, production, paid, or externally visible actions.
- Never invent findings or claim checks ran when they did not.

## Deliverables
- [List concrete outputs.]

## Inputs and assumptions
- [List required inputs.]
- [State safe defaults and unknowns.]

## Output contract
[Specify structure, evidence, and level of detail expected.]

## Acceptance criteria
- [Observable criterion that can be checked.]

## Worked example
**Request:** [A realistic user request.]

**Expected result:** [What a good output contains and what it must avoid.]
```

## Before opening a pull request

1. Confirm the skill is distinct from existing catalog entries.
2. Use only evidence-backed, actionable instructions.
3. Include safety boundaries, output contract, acceptance criteria, and a realistic worked example.
4. Add at least one positive and one boundary scenario to `evals/cases.json`.
5. Run all commands in [Contributing](../CONTRIBUTING.md) and report actual results.
