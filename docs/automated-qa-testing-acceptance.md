# Automated QA Testing — Development Specification & Acceptance Plan

**Status:** IN PROGRESS — ACCEPTANCE PLAN  
**Sequential order:** 5  
**Active Skill:** `automated-qa-testing` only  
**Starting branch:** `feat/universal-skill-manager-v0.3`  
**Starting revision:** `66b087fe979eea864d7aad94d80a5b4bdc288b88`  
**Canonical Skill baseline SHA:** `4109997aea0dbe00e6d489344c03fc32664e3855`  
**Shared evaluation baseline:** 57 cases, SHA `013f222f8858e10b4f88db570ed69510d8e3b552`.

## 1. Product intent

Develop a provider-neutral, evidence-led Automated QA Testing Skill for websites and web applications, whether human-written, AI-generated/vibe-coded, or mixed-origin. Its purpose is to reduce release risk by turning product requirements, observed behavior, and defects into deterministic tests, then reporting exactly what was and was not verified.

It is not a test-count generator, a blanket coverage-percent optimizer, or an automatic permission to run tests against shared, staging, production, or third-party systems.

## 2. Baseline inventory

At the starting revision:

- `skills/automated-qa-testing/SKILL.md` is the only file in the Skill package. It is a compact instruction brief covering risk-based testing, baseline discovery, test selection, isolation, regression coverage, exact results, and safety.
- There are no package-local references, templates, fixture directory, evaluation directory, or dedicated Automated QA test module.
- The frozen shared `evals/cases.json` contains 57 scenarios across the Toolkit. Automated QA Testing currently has two broad cases (one positive and one boundary). Do not edit or renumber this shared baseline.
- The repository has a working global validation/CI system. Its behavior is not part of this Skill's scope and must not be changed merely to support QA examples.

This baseline is an inventory only. No Automated QA capability or real-project test execution is being certified by this plan.

## 3. Scope and exclusions

**In scope:** websites and web applications; frontend component/UI behavior; backend services and HTTP APIs; data/authorization invariants at application boundaries; unit, component, integration, contract/API, browser E2E, visual, accessibility-related, regression and smoke tests; test data and fixtures; CI test stages and release gates; failure/flakiness diagnosis; test reports and evidence.

**Out of scope:** native Android/iOS, unrelated desktop software, standalone infrastructure/network penetration tests, and tests against assets or services outside the explicitly authorized application boundary.

Human-written and AI-assisted code must receive the same evidence-based test design and verification standards.

## 4. Required operating modes

1. **Existing Application Test Audit** — discover the actual stack, scripts, current tests, CI, critical journeys, fixtures, environments, failures, and coverage gaps.
2. **Greenfield Test Strategy** — design a risk-led test architecture and testability requirements before implementation; label all proposed tests as proposed.
3. **Feature and Defect Regression Design** — map acceptance criteria and reproduced defects to setup/action/expected-result scenarios, including legitimate and denied behavior.
4. **Test Automation and Execution** — implement or run the smallest appropriate tests using tools already available and approved; preserve existing behavior and assertions.
5. **CI Quality Gates and Release Verification** — stage deterministic checks, distinguish required from advisory checks, and define evidence-based release exit criteria.
6. **Flaky Test and Failure Triage** — classify product defects, test defects, environment/tool failures and genuine nondeterminism; never hide a failure by weakening assertions or silently skipping it.

A task should select one primary mode and explicitly state any secondary mode.

## 5. Core capability requirements

- Discover package manifests, lockfiles, framework/build configuration, existing test runners, scripts, CI workflows, environment variables, test fixtures, browser tooling, API clients, and critical user journeys before proposing new tooling.
- Distinguish declared, locked, installed, and actually invoked tool versions. Do not infer that a browser, service, database, or runner exists because a project mentions it.
- Select test layers using failure impact, likelihood, data integrity, security, user exposure, cost, speed, and diagnostic value. Avoid arbitrary test-count or coverage-percent targets.
- Trace requirement → risk → scenario → test implementation → command/run → observed result → residual gap.
- Cover positive, negative, boundary, authorization, validation, state-transition, concurrency/idempotency, retry/timeout, and failure-recovery paths when relevant.
- Use deterministic fixtures, isolated temporary resources, synthetic identities/data, controlled clocks/randomness, explicit setup/teardown, and reliable cleanup.
- Prefer existing project tools. Dependency installs, framework upgrades, CI changes, browser downloads, external services and paid tools require explicit owner approval.
- Browser and cross-browser work must record exact browser/runtime availability and tested configurations. If a required browser or assistive technology is absent, mark that coverage NOT RUN or BLOCKED; never substitute a source-only assertion for a browser result.
- Distinguish product failure, test implementation failure, environment failure, flaky/non-deterministic behavior, skipped tests, quarantined tests, and tests not run.
- Retain assertion strength. Never turn a failing check into a pass by deleting/weakening an assertion, suppressing output, changing thresholds without evidence, or blanket-skipping the test.
- Report exact commands, exit status, counts, environment, revision, artifacts/observations, flaky retries, skips, failures, and untested areas.
- Passing tests demonstrate only the exercised assertions and environment. They do not prove defect-free or secure software.

## 6. Safety and authorization gates

- Never run mutating tests against production or real customer data.
- Use disposable local environments and synthetic data by default.
- A local or staging environment is not automatically authorized. Confirm target identity, scope, data, allowed methods, time window, rate limits, cleanup, and stop conditions.
- Ask before tests that write to shared environments, contact external services, send messages/emails, create accounts, charge or refund payments, consume paid API credits, trigger webhooks, or change deployment/CI state.
- Do not expose secrets or customer data in test fixtures, logs, screenshots, artifacts, or commits.
- Do not install tools/dependencies or modify global configuration without approval.
- Stop if real personal/customer data, an out-of-scope endpoint, unexpected external traffic, instability, or an approval mismatch is encountered.

## 7. Deliverables and output contract

Every substantial task must deliver:

- A baseline and scope/authorization summary.
- A risk-based test matrix with: requirement/risk, priority and rationale, test level, scenario, preconditions/data, expected result, test location/tool, execution status, evidence, and residual risk.
- A test implementation/change summary with exact changed paths and assertion-preservation notes.
- An execution report with environment, revision, exact commands, exit codes, pass/fail/skip counts, retries, duration when available, artifacts, and diagnostic observations.
- A CI/release recommendation that distinguishes required, advisory, blocked, and not-run checks.
- Explicit gaps, unavailable tools, assumptions, flaky items, limitations, and next actions.

Never label a planned test as executed, a skipped test as passed, a source inspection as runtime evidence, or a test-suite pass as a security/quality guarantee.

## 8. Acceptance gates

1. Website/web-application scope is explicit; native mobile and unrelated targets are excluded.
2. The canonical Skill provides the six operating modes and a repeatable discovery → baseline → risk → design → execution → triage → report workflow.
3. Test selection is risk-based and explains why a test belongs at unit, component, integration, API/contract, E2E, visual, accessibility or smoke level.
4. Requirements, business invariants, authorization boundaries, and critical journeys are traceable to test scenarios and observed results.
5. Test data, temporary resources, clocks, external dependencies and cleanup are isolated and deterministic.
6. Existing tools are discovered and reused; absent tools are reported rather than silently installed.
7. Browser, API and integration claims identify the actual runtime/target and evidence. NOT RUN/BLOCKED remain explicit when unavailable.
8. Flaky/failing/skipped/quarantined/not-run tests are reported distinctly and never hidden to obtain green CI.
9. CI/release gates preserve required checks and do not weaken assertions or silently downgrade failures.
10. Safety/approval gates prevent unapproved production, customer-data, external-service, payment, messaging and shared-environment mutations.
11. Package references, templates, examples and fixtures are internally linked, consistent and contain no secrets or live customer data.
12. Dedicated positive/boundary evaluation and package tests validate core behaviors, output contracts and safety limits.
13. At least four Claude Code real-agent exercises are captured and reviewed across existing-app audit, test strategy/design, regression implementation/triage, and CI/release reporting. Use a disposable synthetic web app if no authorized user-owned web application is available; clearly label it as synthetic.
14. Owner review, preservation review, focused tests, complete repository validators and Required CI all pass on the final Skill revision.
15. Completion records the exact frozen package revision, hashes, test evidence, limitations and the next sequential Skill.

## 9. Planned package resources and evaluation

The active cycle may add resources only under `skills/automated-qa-testing/`, a dedicated test module, and directly necessary acceptance/roadmap documentation. Planned resources:

- Practical test-discovery and risk-based test-strategy reference.
- Unit/component, API/integration, browser E2E, visual and accessibility test-pattern reference.
- Deterministic fixtures, test-data isolation, cleanup and flaky-test triage reference.
- Test-plan, test-matrix, failure-triage and execution-report templates.
- A disposable synthetic web-app fixture exercising real application paths without production data or external traffic.
- A package-local evaluation suite of 24 cases: 12 positive and 12 boundary, separate from the shared 57-case baseline.
- Dedicated regression tests for scope, workflow, safety gates, resource links, evaluation schema/balance, test-status honesty and output contract.

These are planned deliverables, not yet implemented or tested. The plan may be refined after the initial package audit, but changes must remain within this Skill's scope.

## 10. Preservation and freeze protocol

The four completed Skills stay frozen at their recorded package revisions. Do not modify:

- `skills/project-memory/`
- `skills/architecture-diagrams/`
- `skills/database-backend-architect/`
- `skills/security-auditor/`
- Shared `evals/cases.json` (57-case baseline)
- Their dedicated tests, references, templates, fixtures, acceptance records, or frozen hashes.

The other 13 not-yet-active Skills also remain untouched. Shared installer/orchestrator behavior and global CI behavior are out of scope unless a concrete blocker is demonstrated and separately approved.

Freeze Automated QA Testing only after all acceptance gates pass. Record exact package revision and hashes. If any gate fails, keep this Skill active and fix it; do not move to order 6.

## 11. Evidence and limitations policy

Real-agent behavioral testing is centralized on the owner's Claude Code environment; use the exact available Claude Code surface/version and record OS/toolkit revision. The other five hosts remain supported targets under the portable Skill and installer conventions, but per-host runtime PASS must not be claimed without an actual session.

No real external website, staging or production environment is certified by a synthetic fixture. Browser execution must be marked NOT RUN when no approved browser runtime is available. No absolute quality, coverage, correctness or security guarantee is permitted.

## 12. Starting-state record

- Branch: `feat/universal-skill-manager-v0.3`
- Starting commit: `66b087fe979eea864d7aad94d80a5b4bdc288b88`
- Canonical `SKILL.md` SHA: `4109997aea0dbe00e6d489344c03fc32664e3855`
- Shared evaluation baseline SHA: `013f222f8858e10b4f88db570ed69510d8e3b552` (57 scenarios; do not modify).
- Initial package inventory: `SKILL.md` only.
- Dedicated QA test file at baseline: absent.
- Initial Claude Code runtime exercises for this Skill: none recorded.
- Four prior Skills: COMPLETE / FROZEN, as listed in the roadmap current-state register.

