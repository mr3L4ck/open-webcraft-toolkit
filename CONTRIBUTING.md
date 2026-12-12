# Contributing

Thank you for helping make Open WebCraft Toolkit more useful and accessible. Contributions are welcome from experienced developers, designers, product people, writers, testers, and first-time open-source contributors.

## You do not need to be a developer

You can contribute by:
- Suggesting a new skill or improving an existing skill's instructions.
- Reporting unclear steps, accessibility problems, or confusing documentation.
- Sharing a safe, synthetic example prompt and expected outcome.
- Testing a skill in an agent and reporting the exact host/version and what happened.
- Improving translations, examples, onboarding, and beginner explanations.

### Contribute using the GitHub website

1. Open the repository on GitHub and navigate to the file you want to improve.
2. Use the pencil (**Edit this file**) control.
3. Make a focused change and use GitHub's **Propose changes** flow to create a branch and pull request.
4. Explain the problem, what you changed, and how you checked it. A maintainer will review it.

You can also open an issue first if you are unsure where a change belongs. Do not include private project files, customer information, credentials, or secrets.

## Add a new skill

1. Check [the Skill Catalog](skills/README.md) to avoid duplicates.
2. Copy the structure in [the skill template](docs/skill-template.md) into `skills/<skill-id>/SKILL.md`.
3. Use a lowercase kebab-case folder and matching frontmatter `name`.
4. Include all nine required sections from the template.
5. Add a positive and a boundary scenario to `evals/cases.json`.
6. Run the quality gates below if you can. If you cannot run them, say so; do not claim they passed.

## Principles

- Keep every skill independently usable and portable across selected agent hosts.
- Follow the Agent Skills format and [skill authoring standard](docs/skill-authoring.md).
- Include actionable inputs, workflow, safety boundaries, outputs, acceptance criteria, and a worked example.
- Distinguish verified facts, assumptions, third-party claims, and recommendations.
- Never fabricate reviews, scan results, test results, or compatibility claims.
- Keep scripts narrowly scoped and safe by default. Document all write behavior.
- Do not add third-party dependencies without a clear reason and trade-off.
- Never commit credentials, tokens, private keys, customer data, or private project files.

## Quality gates

Run from the repository root:

```bash
python scripts/validate_skills.py
python scripts/validate_skill_evals.py
python -m unittest discover -s tests -v
python -m compileall -q scripts tests
```

When changing a skill, update positive/boundary scenarios. When changing scripts, add regression tests for normal behavior, failure paths, and safety boundaries.

## Pull requests

Describe the problem, changes, affected skills/scripts, risk, commands, actual results, and limitations. Explain migration or compatibility impacts. Keep changes focused and link related issues.

## Compatibility

A runtime-tested claim must record exact agent product/version, operating system, date, scenario, and observed discovery/invocation result.

## Security

Do not publish exploitable details in public issues. Follow [SECURITY.md](SECURITY.md) for private vulnerability reporting.
