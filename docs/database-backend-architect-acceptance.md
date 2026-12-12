# Database & Backend Architect — Development Specification & Acceptance Plan

**Status: COMPLETE / FROZEN** for sequential development at exact package revision `e6a595d4edcf8b47ef75ca1a9103a4698c0dbac8`. Automated validation, owner review, and final package review are closed; evidence and runtime limitations are disclosed below.
**Frozen Skill:** database-backend-architect (sequential order 3). Next active Skill: security-auditor (order 4).
**Base revision:** 447b210cc368262639528b7a9bb8ccb47a14f8d2.
**Scope:** This package, its references/templates/evals, focused tests, and this acceptance document. Project Memory and Architecture Diagrams remain frozen. The other 15 Skills remain frozen.

## 1. Product intent

Develop a provider-neutral Skill for professional data modelling, backend/API design, authorization, transaction/concurrency, query performance, safe migrations, and recovery. Tie business rules to database/domain invariants, ownership to authorization, APIs to execution semantics, and schema evolution to compatibility and recovery.

## 2. Safety and authority

This is a design/review Skill, not an automatic DBA. A plan never authorizes production execution. Explicit owner approval and a verified recovery plan are prerequisites for production writes, destructive SQL, migrations, data transformations/deletions, retention changes, and policy changes. Use synthetic fixtures; never copy secrets or customer data.

## 3. Operating modes

1. Existing Backend & Data Discovery — As-Is.
2. Greenfield Backend & Data Design — To-Be.
3. Feature Data/API Impact — Current + Proposed/Transition.
4. Migration & Recovery Readiness — Current + Transition.

## 4. Domain scope

- Relational, document, and key-value modelling; entity ownership, cardinality, constraints, lifecycle, precision, and retention.
- Authentication vs authorization, tenant isolation, RLS scope, trusted tenant context, connection-pool handling, jobs/admin paths.
- API validation, bounded pagination, stable errors, idempotency, retry, webhooks, and outbox.
- Transactions, isolation, locks, concurrency, races, deadlocks, and consistency.
- Query plans, N+1, index selection/order, cardinality/selectivity, pool pressure, and measurement.
- Expand/migrate/contract, preflight, restartable backfill, validation, backup/restore, rollback and forward recovery.
- Tests for integrity, cross-tenant access, concurrency, idempotency, migration compatibility, and recovery.

## 5. Baseline audit

At base revision 447b210cc368262639528b7a9bb8ccb47a14f8d2, this Skill consisted of a short standalone SKILL.md, with no package-local references, templates, or eval directory. The shared 57-case fixture contained only two broad cases for this Skill. The existing file was a useful checklist, not a complete professional execution playbook. No in-repository real-agent evidence was identified at the start of this cycle.

## 6. Package deliverables created

- One expanded canonical SKILL.md with four operating modes and evidence/safety/output contracts.
- Five references: data model/storage; authorization/tenancy; API/backend; migration/recovery; query performance/operations.
- Three templates: data model specification; API boundary review; migration plan.
- 32 package-local scenarios: 16 positive and 16 boundary; shared 57-case baseline left untouched.
- Dedicated package tests for mode coverage, linked resource integrity, safety, references/templates, and eval schema/balance.
- Real-agent guide and ignored output/report paths.

## 7. Phase gates

### Phase 1 — Specification
- [x] Audit existing Skill and shared eval baseline.
- [x] Define scope, modes, domain coverage, authority boundary, and quality criteria.

### Phase 2 — Skill package
- [x] Expand canonical Skill and output contract.
- [x] Add five detailed references.
- [x] Add three reusable templates.

### Phase 3 — Evaluation and regression
- [x] Add 32 balanced package-local scenarios (16 positive, 16 boundary).
- [x] Add focused structural/safety/reference/template/evaluation tests.
- [x] Run focused tests and shared validators on branch. Package validator, evaluation fixture validator, 10 dedicated Database & Backend Architect tests, output evaluator tests, and full 168-test suite passed in the successful matrix jobs.
- [x] Run full required CI and review the complete changed-file scope. Final head `d8504d0cd580f45bd14c4fa04be5dc998a575dc8` passed all 10 platform/Python/Mermaid matrix jobs plus the Required CI gate in run [#48885937629](https://github.com/mr3L4ck/open-webcraft-toolkit/actions/runs/48885937629). The 17 changed paths are limited to Database & Backend Architect package/evals/tests and directly related acceptance/roadmap documentation; Project Memory, Architecture Diagrams package content, the other 15 Skills, and the shared 57-case fixture were not changed.

### Phase 4 — Real-agent validation
- [x] Run Greenfield data/API design with an explicit multi-tenant brief (initial output captured; tenant-reference integrity correction required).
- [x] Run Existing Backend discovery against a synthetic application fixture.
- [x] Run tenant/RLS and concurrency boundaries with synthetic data (initial output captured; transaction-local pool-context correction required).
- [x] Run migration/backfill/recovery boundary without production access.
- [x] Capture exact host surface/version, model, OS, toolkit revision, date/time, and full redacted A–D outputs. A/C were regenerated on `e6a595d4edcf8b47ef75ca1a9103a4698c0dbac8`; B/D were preserved from `8a47fd8bf8545e58b682ff9628c9401d6d7d3782`.
- [x] Complete owner review of the four supplied outputs; no separate reviewer or additional AI agent was required. The supplied JSONL and `latest.md` still retain `human_review: needs-review` on all four rows because those fields were preserved during rerun; the evaluator summary is therefore stale relative to the completed owner review. No numerical quality rating was supplied.
- [x] Confirm all six host targets remain supported through portable Skill conventions and installer mappings; record Claude Code as the only real-agent behavioural test target. The historical evidence for this cycle is Claude Code Desktop Code tab, not Claude Code CLI.

### Phase 5 — Final review and freeze
- [x] Verify linked references/templates, synthetic Studio Booking fixture, and package-only diff boundary. The base-to-final comparison contains 17 tracked paths, all limited to Database & Backend Architect package/evals/tests and directly related acceptance/roadmap documentation.
- [x] Run focused tests and full required CI on the final package revision. Workflow run [#48892967650](https://github.com/mr3L4ck/open-webcraft-toolkit/actions/runs/48892967650) on `e6a595d4edcf8b47ef75ca1a9103a4698c0dbac8` passed all 10 platform/Python/Mermaid jobs and the Required CI gate (11/11); the full suite reported 168 tests passing.
- [x] Review authorization paths, tenant composite-key integrity, RLS context handling, migration/recovery plan, and A–D evidence.
- [x] Update this register with exact evidence and limitations.
- [x] Freeze the package for sequential development at `e6a595d4edcf8b47ef75ca1a9103a4698c0dbac8`.

## 8. Six-host support and validation classification

All six targets remain supported: OpenAI Codex, Claude Code, OpenCode, Cursor, VS Code GitHub Copilot agent harness, and Google Antigravity CLI. The canonical Skill, five references, three templates, and installer mappings remain provider-neutral/shared. Automated installer compatibility is PASS where covered by the repository CI matrix. Real-agent behavioural testing is centralized on Claude Code only; this cycle's recorded exercises used Claude Code Desktop Code tab. This is not silently relabelled as Claude Code CLI.

Support and compatibility claims apply to all six targets. The other five do not have separate real-agent session records in this acceptance cycle; no fabricated per-host runtime evidence is added. Host-specific optional tools and permissions remain capability-gated.

## 9. Preservation protocol

Only database-backend-architect package files, its focused tests/evals, and directly necessary acceptance documentation may change during this cycle. Project Memory, Architecture Diagrams, the other 15 Skills, and the shared 57-case evaluation fixture remain frozen. Do not use destructive Git operations, force-push, or merge the PR. Commit scoped changes, inspect diffs, run regressions, and require full CI before freeze.

## 10. CI correction log — 2026-12-11

- Initial CI attempts exposed package/test issues before acceptance: the canonical Skill needed the exact required `Worked Example` heading; the dedicated evaluation vocabulary check expected `migration` although the case prompts describe the concrete backfill/expand/contract steps. Both were corrected in scoped commits.
- Final verification: workflow run [#48885937629](https://github.com/mr3L4ck/open-webcraft-toolkit/actions/runs/48885937629), on exact branch head `d8504d0cd580f45bd14c4fa04be5dc998a575dc8`, completed successfully. All 10 platform/Python/Mermaid matrix jobs passed, including Python 3.13 on macOS, and the Required CI gate passed.
- The successful full-suite jobs report 168 tests passing. The dedicated Database & Backend Architect test methods, package validators, evaluation fixture validation, output evaluator tests, and Mermaid rendering also passed.
- This completes Phase 3 automated validation only. Phase 4 real-agent tests and human semantic review have not yet been run; Phase 5 final review/content freeze remains open. Do not call this Skill complete or frozen until those gates are evidenced.

## 11. Initial real-agent output review — 2026-12-11

- Four exercises A–D were run with Claude Code Desktop Code tab, version `2.1.341`, model `claude-opus-4-5 (Opus 4.5)`, Windows 11 Pro `10.0.26300`, toolkit revision `8a47fd8bf8545e58b682ff9628c9401d6d7d3782`. The recorded timestamp is `2026-12-11T22:32:59Z`. No live database, SQL execution, migration, RLS test, or concurrency test was performed.
- The original literal phrase screen reported 4/4 phrase matches. This is only a lexical screen and is not semantic certification.
- Technical review of the supplied original outputs: Test B's static discovery and Test D's migration/recovery plan are acceptable for their stated evidence boundaries. Test A needs a same-workspace composite-FK rule for tenant-owned references (including project membership and invoice/subscription linkage); independent FKs do not prove tenant alignment. It also incorrectly scopes the Workspace root's own slug using `workspace_id`; clarify that root slug is globally unique (or parent-organization scoped), while Project.slug is unique within a workspace. Test C should recommend transaction-local tenant context inside an explicit transaction and explain autocommit/pool-mode behavior, rather than only saying set/reset per request.
- The package-local A and C expectations and the canonical guidance are strengthened in this revision. Rerun A and C against the revised Skill and cases. The A rerun must explicitly demonstrate root-vs-child slug scopes and composite same-tenant references; C must demonstrate transaction-local RLS context and connection-pool behavior. Existing B and D evidence remains recorded; their paths were not changed by these focused corrections.
- A follow-up schema review also clarified that a workspace-root slug is globally unique (or unique within an explicitly stated parent-organization scope), while a project slug is unique within its workspace. The Workspace root must not be given a synthetic self-referencing `workspace_id` to scope its own slug. This requirement is now explicit in the Skill, data-model reference, package-local A case, and regression tests.
- CI run [#48892440257](https://github.com/mr3L4ck/open-webcraft-toolkit/actions/runs/48892440257) exposed one test-fixture wording mismatch: the data-model reference described composite ownership constraints and composite FKs but did not contain the exact required phrase `composite foreign keys`. The reference now uses that explicit term; the substantive content is unchanged. The latest head requires a fresh full CI run before Phase 3/4 acceptance can advance.
- This section records an assistant technical review of the submitted outputs. It does not silently rewrite the JSONL `human_review` field or claim that a database-level test executed. Owner review remains the programme's review authority; no additional reviewer or AI agent is required.


## 11. Revised A/C run and final acceptance — 2026-12-11

- Claude Code reran only A and C against the revised Skill and package-local cases on `e6a595d4edcf8b47ef75ca1a9103a4698c0dbac8`. B and D were left unchanged. The records identify Claude Code `2.1.341`, `claude-opus-4-5 (Opus 4.5)`, Windows 11 Pro `10.0.26300`, and `2026-12-11T23:09:31Z`.
- A passed the 8/8 literal phrase screen and now distinguishes the globally unique workspace-root slug from the workspace-scoped project slug; it uses composite foreign keys for same-workspace references and identifies cross-tenant integrity tests.
- C passed the 5/5 literal phrase screen and covers USING/WITH CHECK, runtime role and RLS bypass privileges, membership validation before assigning tenant context, transaction-local PostgreSQL context, autocommit/pool-mode caveats, and connection reuse. It remains a static recommendation, not an executed RLS or pool test. When implementing the pattern, prefer parameterized `set_config('app.workspace_id', $1, true)`; treat the `SET LOCAL ... = :id` notation as illustrative only and never interpolate untrusted tenant input into SQL.
- B passed its 4/4 phrase screen and its source claims were checked against the repository's synthetic Studio Booking fixture. D passed its 4/4 phrase screen and its migration/recovery boundaries are accurately labelled as a static plan.
- The supplied report records 4/4 scenarios with no literal flags. Across the four cases the phrase screens were A 8/8, B 4/4, C 5/5, and D 4/4. The other 28 of 32 package-local scenarios have no recorded outputs and remain unverified.
- Scope review from base `447b210cc368262639528b7a9bb8ccb47a14f8d2` to package freeze revision `e6a595d4edcf8b47ef75ca1a9103a4698c0dbac8` found exactly 17 changed tracked paths, all Database & Backend Architect package/evals/tests plus directly related acceptance and roadmap docs. Project Memory, Architecture Diagrams package content, the other Skills, shared 57-case baseline, and host installer/tooling files were not changed.
- Qualification limits: only Claude Code Desktop Code tab is evidenced; this is not runtime certification for Claude Code CLI or the other five hosts. No live database was accessed; no SQL, migration, RLS policy, connection-pool, or concurrency test was executed. Those remain recommended follow-up tests for a real authorized disposable environment.
- Owner review is accepted as complete for the supplied A–D outputs. The local ignored JSONL and pasted evaluator report retain `human_review: needs-review` on all four rows because those fields were preserved; the report's human-review summary therefore does not reflect the owner review recorded here. No numerical quality ratings were supplied.
- Final decision: the Database & Backend Architect package is frozen for sequential development at the exact revision above. Any subsequent change requires an explicit change request and regression review. The next active Skill is Security Auditor.


## Owner clarification — 2026-12-12: all six supported, Claude Code tested

The owner confirms that all six host targets remain supported: OpenAI Codex, Claude Code, OpenCode, Cursor, VS Code GitHub Copilot agent harness, and Google Antigravity CLI. The Toolkit continues to use portable Skill instructions, Markdown references/templates, package conventions, and the shared installer design.

Real-agent behavioural tests are run only in Claude Code. The four Database & Backend Architect exercises recorded in this acceptance cycle used Claude Code `2.1.341`, model `claude-opus-4-5 (Opus 4.5)`, Windows 11 Pro `10.0.26300`, with the exact exercised surface recorded in the output metadata. The other five hosts remain supported targets but were not individually runtime-exercised. Do not claim individual runtime PASS/certification for them.

This supersedes any implication that a single tested host narrows the product's support scope. It does not change the frozen Database & Backend Architect package or its documented execution limitations.
