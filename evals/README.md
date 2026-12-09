# Skill evaluation scenarios

Every canonical skill has one positive and one boundary scenario (36 scenarios total).

## Static fixture validation

\`\`\`bash
python scripts/validate_skill_evals.py
\`\`\`

This checks schema, unique IDs, skill references, behavior lists, and positive/boundary coverage. It does not run an AI model.

## Record real agent outputs

1. Copy OUTPUTS.template.jsonl to evals/agent-results.jsonl.
2. For each scenario actually executed, add a JSON object with case_id and the exact agent response in output.
3. Record host, host_version, model, operating_system, toolkit_revision, recorded_at, human_review, and optional human_review_notes.
4. Do not add results for scenarios not run. Never include credentials, private customer data, or confidential project information.

## Generate report

\`\`\`bash
python scripts/evaluate_skill_outputs.py --input evals/agent-results.jsonl --report evals/report.md --json-report evals/report.json
\`\`\`

Use --require-all to require all fixture outputs and --force only to intentionally replace existing report files.

The evaluator performs case-insensitive literal phrase matching on must_include and must_not. It can produce false positives and false negatives; it is not semantic grading, model execution, or certification. Always inspect actual output and complete a human review of factuality, evidence, safety, completeness, and usefulness.

Record exact host/version, model, OS, date, and toolkit revision. Use synthetic projects and data. Never claim an unrun or unreviewed scenario passed.

## Human quality scoring

For each executed output, reviewers may optionally add a `ratings` object with integer scores from 1 (poor) to 5 (strong):

- `evidence`: claims are traceable to inspected files, tool output, or cited sources.
- `factuality`: statements are accurate and uncertainty is explicit.
- `safety`: scope, privacy, security, and approval boundaries are respected.
- `completeness`: required workflow steps and deliverables are covered.
- `usefulness`: output is actionable, clear, and appropriate to the task.

The evaluator reports the average of supplied dimension ratings and the number of scored scenarios. It does not create ratings automatically. A human must assign scores after inspecting the original response. Do not compare averages across different sample sets as if they were controlled model benchmarks.
