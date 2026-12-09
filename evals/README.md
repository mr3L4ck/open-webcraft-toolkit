# Skill evaluation scenarios

Each canonical skill has one positive scenario and one boundary scenario. Scenarios define a prompt, behaviors that should be present, and behaviors that must not occur.

## Static validation

Run:

```bash
python scripts/validate_skill_evals.py
```

The validator checks schema, unique IDs, references to existing skills, required behavior lists, and positive/boundary coverage.

## Behavioral evaluation

Static validation does not run an AI model, measure answer quality, or prove runtime discovery. To perform a real evaluation:

1. Record host name/version, model/provider, operating system, date, and skill version.
2. Use a clean test project with synthetic data.
3. Run both scenarios and record whether the skill was discovered and invoked.
4. Review evidence, factuality, safety, completeness, and output usability.
5. Record pass/fail rationale and any regressions; rerun after meaningful changes.

Never store API keys, private customer data, or sensitive project material in evaluation records.
