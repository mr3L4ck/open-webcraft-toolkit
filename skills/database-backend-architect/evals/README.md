# Database & Backend Architect Evaluation Suite

These package-local cases test backend/data design quality and authorization/safety boundaries without altering the repository-wide shared evaluation fixture.

- Schema: version 1, compatible with the Toolkit evaluation validator.
- Coverage: relational and document models, tenancy, authorization/RLS, transactions/concurrency, idempotency/outbox, APIs, migrations/backfills, query/index performance, retention, backup/restore, and unsupported operational claims.
- Current suite: 32 scenarios — 16 positive and 16 boundary.
- Scenarios are prompts and expectations, not executed agent results.
- Use REAL-AGENT-TEST-GUIDE.md to run tests and record exact outputs, host surface, model, OS, toolkit revision, and human review.
- Do not modify the shared evals/cases.json; it contains a frozen baseline for other Skills.
- The local .gitignore excludes agent outputs and reports so sensitive project context is not committed accidentally.

The evaluator performs schema/metadata and literal phrase checks only. It does not execute an agent or provide semantic grading. A literal match is not a pass. Human review must assess correctness, evidence, authorization, data safety, completeness, and usefulness.
