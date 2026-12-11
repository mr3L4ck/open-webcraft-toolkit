# Database & Backend Architect — Development Specification & Acceptance Plan

**Status:** Phase 3 — package/evaluation baseline prepared; validation and real-agent execution remain pending.
**Active Skill:** database-backend-architect (sequential order 3).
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
- [ ] Run focused tests and shared validators on branch.
- [ ] Run full required CI and review the complete changed-file scope.

### Phase 4 — Real-agent validation
- [ ] Run Greenfield data/API design with an explicit multi-tenant brief.
- [ ] Run Existing Backend discovery against a synthetic application fixture.
- [ ] Run tenant/RLS and concurrency boundaries with synthetic data.
- [ ] Run migration/backfill/recovery boundary without production access.
- [ ] Capture exact host surface/version, model, OS, toolkit revision, date/time, full redacted outputs, and human review.
- [ ] Do not infer six-host runtime certification from a single host.

### Phase 5 — Final review and freeze
- [ ] Verify all links, fixture integrity, and package-only diff boundary.
- [ ] Run focused tests and full required CI on final head.
- [ ] Review authorization matrix, integrity constraints, migration recovery, and evidence quality.
- [ ] Update this register with exact evidence and limitations.
- [ ] Freeze only when in-scope gates pass; otherwise retain active status.

## 8. Preservation protocol

Only database-backend-architect package files, its focused tests/evals, and directly necessary acceptance documentation may change during this cycle. Project Memory, Architecture Diagrams, the other 15 Skills, and the shared 57-case evaluation fixture remain frozen. Do not use destructive Git operations, force-push, or merge the PR. Commit scoped changes, inspect diffs, run regressions, and require full CI before freeze.

## 9. CI correction log — 2026-12-11

- Initial CI attempts exposed package/test issues before acceptance: the canonical Skill needed the exact required `Worked Example` heading; the dedicated evaluation vocabulary check expected `migration` although the case prompts describe the concrete backfill/expand/contract steps. Both were corrected in scoped commits.
- The most recent completed run before this note (#314, commit `a626a7536b84412630fe73ba4b5f5477bf1d18e4`) still executed the pre-correction test source and failed only the stale literal-word expectation in `test_case_suite_is_balanced_unique_and_domain_specific`; its 168-test Linux job reports 167 pass and one failure. Mermaid rendering passed. It is not the current branch head.
- The current branch head includes the vocabulary assertion correction at `0d16f067eba1105b9d989c41882d224a76c8b301`. A fresh full CI run on this exact revision is required before Phase 3 can be marked complete. Do not interpret prior failing runs as a final verdict or report PASS until the latest-head workflow succeeds.
