# Project Model and Deep Inspection Playbook

Use this playbook for existing applications, unfamiliar repositories, monorepos, complex features, handoffs, or architecture changes. Build a traceable model of how the system works—not a directory inventory.

## Principles

1. Follow behavior, not filenames. README claims, generated comments, type declarations, diagrams, and scaffold defaults are leads, not proof.
2. Trace critical user journeys across client, API, middleware, authorization, domain logic, persistence, integrations, outcomes, and tests.
3. Separate static source evidence from executed tests and runtime observations. Code inspection does not prove deployed behavior.
4. Unknown is not false. If an edge is not inspected, mark it Unknown or Not inspected.
5. Use bounded depth: prioritize critical journeys, sensitive data, authorization boundaries, and changed areas. Do not recursively dump the repository.
6. Treat human-built and AI-generated code identically; polished generated documentation does not increase evidence strength.

## Pass 1 — Resolve the system boundary

- Confirm repository root and requested app/package boundary. Inspect workspace manifests, build files, and Git state.
- Identify deployable units: frontend, API/services, workers, admin apps, shared libraries, infrastructure, and external systems.
- Find real entry points and registration mechanisms: router setup, server bootstrap, dependency-injection modules, event consumers, scheduled jobs, and framework conventions.
- Record inspected scope and plausible sibling packages not inspected.
- If multiple roots remain plausible, stop before writing and ask one focused question.

## Pass 2 — Build a component and relationship map

For each important component record: stable name and responsibility; kind (screen, route, middleware, service, model, store, job, integration, deployment unit, test); entry point and repository-relative evidence path; interfaces; callers and dependencies; state/data read or changed; controls/trust boundaries; evidence classification, revision/date, and inspection limits.

Represent relationships explicitly: screen calls API client; client targets route; route passes through middleware; handler invokes service; service reads/writes entity; job publishes event; test covers handler. Do not infer edges from naming similarity.

## Pass 3 — Trace critical journeys end to end

Choose a small representative set based on product importance and risk (sign-up/login, primary create/update flow, tenant-scoped read, payment/refund, file upload, admin action). Trace as far as evidence permits:

1. User action and UI entry point.
2. Client event handler, state transition, validation, API client call.
3. HTTP/RPC/event contract: method, path/topic, request/response shape, errors.
4. Route registration and exact handler/controller.
5. Middleware order: authentication, session, rate limit, parsing, validation, authorization, other guards.
6. Server-side authorization: actor, resource, operation, ownership/tenant scope, enforcement point.
7. Domain/service logic and business invariants.
8. Data access: model/repository/query, table/collection, transaction, constraints, indexes, schema/migration.
9. External calls, queues, webhooks, storage, background work, failure/retry behavior.
10. Response mapping and UI success, empty, loading, and error states.
11. Tests covering each important edge and critical edges without tests.

Use this table in ARCHITECTURE.md:

| Journey | UI/client | Contract/route | Middleware/authz | Domain/service | Data/integration | Result/tests | Status/gaps |
|---|---|---|---|---|---|---|---|
| | | | | | | | Not inspected |

A journey is Complete only when every material link is evidenced. Otherwise mark it Partial and name exactly where the trace stops. A hidden frontend screen or present token does not prove a protected route.

## Pass 4 — Model data ownership and authorization

For each important resource identify data owner/tenant; actors and allowed operations; server-side enforcement; query scoping and mutation checks; relationships and constraints; sensitive data class and flow; retention/deletion/export/backup/restore when evidenced.

Use an authorization matrix:

| Actor | Resource | Operation | Expected rule | Enforcement location | Test/evidence | Status |
|---|---|---|---|---|---|---|
| | | | | | | Unknown |

This is an evidence map, not a security certification. If enforcement exists only in a client, URL, or caller-supplied tenant ID, record a gap; never promote it to verified server authorization.

Trace data lineage from collection through validation, storage, readers, processors, logs, retention, and deletion. Record sanitized data classes/field names only; never copy live values or customer records.

## Pass 5 — Inspect operational and failure paths

For critical components inspect timeout/retry/idempotency/duplicate submission and partial failure; queue redelivery/dead letters; transaction and concurrency boundaries; migration order/compatibility/rollback/backup dependency; environment boundaries and secret references (names only); logs/metrics/traces/health/alerts/runbooks; deployment/rollback ownership.

Infrastructure-dependent behavior remains Unknown or Not runtime verified unless actually inspected.

## Pass 6 — Map verification to behavior

Distinguish: test exists; test inspected; test executed; test passed on a stated revision/environment; integration/staging/production behavior observed. A passing unit test supports only its covered unit and assertions, not an entire workflow, integration, tenant boundary, or production release.

## Dependency and toolchain provenance

When framework or tool versions affect behavior, record the layers separately:

| Package/tool | Declared range | Lockfile-resolved | Installed in inspected environment | Runtime-observed | Evidence/date |
|---|---|---|---|---|---|
| | | | Unknown | Unknown | |

A manifest proves the declared constraint, not the installed version. A lockfile proves its resolution, not that the current environment installed it. A package-manager listing proves the installed version only for the inspected environment. Runtime-observed requires explicit process/runtime evidence. If layers differ, explain whether the difference is expected or unresolved; do not guess.

## Evidence and coverage model

Use both a claim status and coverage state.

- Claim status: Verified, Owner-stated, Observed, Accepted, Proposed, Assumption, Unknown, Stale / Superseded.
- Coverage: Complete for stated scope, Partial, Not inspected, Blocked, Not applicable.
- Runtime: Not runtime verified, Local observed, Test/staging observed, Production observed—only when that environment was actually inspected.

For important claims capture repository-relative path plus symbol/section or stable line range; branch/commit or snapshot; checked date/time; and what the evidence does not prove.

Use a coverage table:

| Area | Scope inspected | Coverage | Evidence | Known gap / next inspection |
|---|---|---|---|---|
| Frontend journeys | | Not inspected | | |
| Route/API registration | | Not inspected | | |
| Authentication/authorization | | Not inspected | | |
| Data model/migrations | | Not inspected | | |
| Integrations/jobs | | Not inspected | | |
| Tests/CI | | Not inspected | | |
| Deployment/operations | | Not inspected | | |

Never derive a numeric completeness score from number of files read. Prefer explicit coverage and concrete gaps.

## AI-generated / vibe-coded project checks

- Treat generated summaries, TODOs, comments, scaffold defaults, example data, and AI-authored diagrams as unverified.
- Trace actual framework bootstrap and route/service registration; generated files may be unused, duplicated, or stale.
- Verify that security checks execute server-side on the real route, not merely exist in a helper.
- Inspect actual data adapters and environment selection; mock/in-memory storage is not production persistence.
- Separate demo/sample data from persisted customer data.
- Match tests to current handlers and assertions; test-file existence or an unrelated green suite proves little.
- Mark incomplete scaffolds/placeholders Partial or Not implemented even when UI labels say complete.

## Memory synthesis

- PROJECT.md: stable product intent and constraints.
- ARCHITECTURE.md: components, links, traces, authorization/data flows, coverage gaps.
- DECISIONS.md: accepted choices, rationale/options/supersession.
- STATUS.md: current phase, actual work, checks, blockers, next action.
- SECURITY.md: authorized sanitized observations and untested controls.
- Link authoritative paths; do not duplicate code or large excerpts. Update only affected files and preserve owner text/history.

## Stop conditions

Stop before writing or claiming a result if root/monorepo boundary is ambiguous; source access is incomplete; critical behavior depends on unavailable credentials/services/production; review authorization is unclear; evidence conflicts cannot be reconciled; or inspection requires unapproved dependency installation, migrations, data mutation, or external calls.

Report inspected scope, where traces stop, unknowns, and one safe next action.