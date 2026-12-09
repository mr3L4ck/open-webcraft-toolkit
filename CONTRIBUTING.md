# Contributing

Thanks for helping improve Open WebCraft Toolkit.

## Principles

- Keep every skill independently usable and portable across selected agent hosts.
- Follow the Agent Skills format and docs/skill-authoring.md.
- Include actionable inputs, workflow, safety boundaries, outputs, acceptance criteria, and a worked example.
- Distinguish verified facts, assumptions, third-party claims, and recommendations.
- Never fabricate reviews, scan results, test results, or compatibility claims.
- Keep scripts narrowly scoped and safe by default. Document all write behavior.
- Do not add third-party dependencies without a clear reason and trade-off.
- Never commit credentials, tokens, private keys, customer data, or private project files.

## Quality gates

```bash
python scripts/validate_skills.py
python scripts/validate_skill_evals.py
python -m unittest discover -s tests -v
python -m compileall -q scripts tests
```

When changing a skill, update positive/boundary scenarios. When changing scripts, add regression tests for normal behavior, failure paths, and safety boundaries.

## Pull requests

Describe the problem, changes, affected skills/scripts, risk, commands, actual results, and limitations. Explain migration or compatibility impacts.

## Compatibility

A runtime-tested claim must record exact agent product/version, operating system, date, scenario, and observed discovery/invocation result.

## Security

Do not publish exploitable details in public issues. Follow SECURITY.md for private vulnerability reporting.
