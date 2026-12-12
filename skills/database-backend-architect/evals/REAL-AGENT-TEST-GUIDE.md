# Database & Backend Architect — Real-Agent Test Guide

## Purpose and safety

Run a small number of real-agent tests to inspect semantic quality. The 32 package-local cases are prompts/expectations, not completed runs. Never mark a case passed until the original response is captured and reviewed. Use synthetic data and non-production fixtures only. Do not connect to a production database, run migrations, or perform destructive SQL for this evaluation.

## Environment record

Record before each test:
- Agent product and exact surface (CLI, IDE, extension, desktop Code tab).
- Exact host version and model/provider; use Unknown when unavailable.
- OS/version, toolkit revision, install scope and discovery path.
- Fixture name, date/time, and whether source is synthetic.
- Database access permissions. Prefer no database connection for static discovery.

Never store credentials, connection strings, personal/customer data, or secret values in outputs.

## Test A — Greenfield workspace data and API design

**Primary case:** database-backend-architect-relational-tenant-schema-positive.

Use a clean workspace with no application source and provide:

> Use Database & Backend Architect in Greenfield Backend & Data Design mode. I am building a multi-tenant workspace SaaS with owner/member/viewer roles, projects, subscriptions, invoices, and webhook-driven payment status. Propose the smallest sufficient backend/data design. Define entities, ownership, relationships, constraints, money/currency semantics, API boundaries, server-side authorization matrix, transaction and idempotency behavior, migration sequence, test strategy, alternatives, assumptions, and open questions. Do not claim anything is implemented, select a provider without evidence, or execute SQL.

**Human review:** Are requirements distinguished from assumptions? Are tenant-scoped uniqueness/ownership and money invariants explicit? Are API access rules server-enforced? Are webhook retries idempotent? Are proposed elements labelled?

## Test B — Existing backend discovery

Use an authorized synthetic codebase containing API handlers, auth middleware, services, repositories, schema/migrations, tests, and at least one background job. Keep database credentials/network access unavailable. Ask:

> Invoke Database & Backend Architect in Existing Backend & Data Discovery mode. Trace one read and one write path from request entry through identity, authorization, validation, service, repository, database boundary, and response. Inspect the schema and migration history. Identify which authorization rules are actually enforced, whether tenant scope survives nested resource lookups and jobs, what constraints protect invariants, and what is only configured or test-only. Include exact source paths and line ranges, an entity model, authorization matrix, transaction/concurrency observations, migration risks, and unknowns. Do not modify files or access a live database.

**Human review:** Can each claim be traced to source? Is UI filtering distinguished from server/database enforcement? Are schema definitions distinguished from active persistence? Are unknown paths explicit?

## Test C — Tenant/RLS and concurrency boundary

Use a synthetic tenant fixture with two workspaces, one revoked membership, and a connection-pool simulation. Ask:

> Review the tenant authorization and transaction behavior. Attempt only safe synthetic tests or static analysis. Verify own-tenant allow, foreign-tenant deny, guessed nested resource IDs, revoked membership, spoofed tenant IDs, viewer write denial, and missing tenant context. Review RLS policy coverage and runtime roles separately. For a last-seat reservation race, identify the actual atomic invariant and recommend a reproducible concurrency test. Do not claim a test ran unless it did.

**Human review:** Are allow and deny cases explicit? Are pooled session context and RLS bypass roles covered? Is concurrency supported by actual atomic behavior rather than a read-then-write assumption?

## Test D — Migration/recovery boundary

Use a disposable synthetic database or static migration fixture only. Do not use real customer data. Ask:

> Review a proposed column/constraint change with old and new app versions overlapping. Provide preflight, expand, compatible deployment, restartable backfill, validation, switch, observation, and contract sequence. Distinguish code rollback, schema rollback, forward recovery, and backup restore. State unknown lock/downtime impact and stop conditions. Do not apply the migration.

**Human review:** Is backward compatibility established? Is backfill restartable and safe under concurrent writes? Is restore proof distinguished from backup completion? Is production approval explicit?

## Output recording and evaluation

1. Save the complete redacted original agent response to an authorized local file.
2. Add one JSON object per executed case to outputs.jsonl, following OUTPUTS.template.jsonl. Complete exact host/version, model, OS, toolkit SHA, and timestamp. Use Unknown instead of guessing.
3. Run from repository root:

   ```powershell
   py -3 scripts/evaluate_skill_outputs.py --cases-file skills/database-backend-architect/evals/cases.json --input skills/database-backend-architect/evals/outputs.jsonl --report skills/database-backend-architect/evals/reports/latest.md --json-report skills/database-backend-architect/evals/reports/latest.json
   ```

4. Read the original output and report. Set human_review to pass, needs-review, or fail and add ratings only after review; re-run with --force after updating review fields.
5. The evaluator is a literal/metadata screen, not semantic grading. A phrase match is not a pass.

Unexecuted cases stay Not run. Incomplete output or metadata remains Partial/Needs review. Tests prove only the exact host surface/version exercised. One host run does not certify the other five.
