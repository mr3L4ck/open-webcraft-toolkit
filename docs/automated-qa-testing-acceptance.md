# Automated QA Testing — Development Specification & Acceptance

**Status:** IMPLEMENTATION AND GITHUB CI PASS on `bab2f77`; follow-up documentation/CI cleanup run and four Claude Code real-agent exercises pending
**Sequential order:** 5 | **Active Skill:** automated-qa-testing only
**Branch:** feat/universal-skill-manager-v0.3
**Starting revision:** 66b087fe979eea864d7aad94d80a5b4bdc288b88
**Baseline Skill blob:** 4109997aea0dbe00e6d489344c03fc32664e3855
**Frozen shared eval baseline:** 57 cases; blob 013f222f8858e10b4f88db570ed69510d8e3b552

## Product intent and scope

Build a provider-neutral, evidence-led QA Skill for websites and web apps, including human-written, AI-generated/vibe-coded and mixed-origin products. Convert requirements and implementation evidence into deterministic risk-based tests, execute through real available tools, diagnose failures without hiding defects, and report precisely what was and was not verified. Native Android/iOS, unrelated desktop software, standalone infrastructure penetration tests and out-of-scope systems are excluded.

## Starting baseline

At the starting revision the QA package contained only SKILL.md. No QA references, templates, package-local evaluations, synthetic fixture or dedicated test module existed. Shared evals/cases.json contains 57 Toolkit scenarios and must remain unchanged. Existing global validation and Required CI already discover tests; no global CI change is required just to add package tests.

## Architecture and engine policy

- Existing-project-first: inspect manifests, lockfiles, scripts, runner config, browsers, tests and CI; reuse suitable configured runner and never force a migration.
- JS/TS unit/component: existing runner first; Vitest is a suitable option, with Jest or another configured runner also valid.
- New suitable browser E2E: Playwright preferred. Cypress is a first-class alternative and the natural preference for an established Cypress project.
- API/integration: native project tools first; Playwright APIRequestContext, Cypress request APIs or language-native HTTP clients only when actually present.
- Other stacks: configured native runners such as pytest/unittest, PHPUnit/Pest, JUnit via Maven/Gradle, dotnet test, go test, RSpec/Minitest or cargo test. These examples are not runtime certification claims.
- Adapter guidance is not proof each engine/language ran. Verify installed versions, provider requirements and actual execution.
- Visual comparison requires a configured comparator and approved baseline. Automated accessibility scanning is not WCAG certification.
- Missing tools are reported. Dependency/browser installs, paid services, external systems and CI changes require explicit owner approval.

## Operating modes

1. Existing Application QA Audit.
2. Greenfield QA Strategy.
3. Feature Acceptance & Regression Design.
4. Test Automation & Execution.
5. Failure & Flakiness Triage.
6. CI & Release Quality Assurance.

Greenfield designs remain Proposed until implemented and executed. Substantial work selects one primary and any secondary mode.

## Core capability requirements

Discover implementation/config/tests/CI; establish baseline and pre-existing failures; risk-rank product invariants; trace requirements to scenarios/tests/commands/results; select unit/component/integration/API/contract/E2E/visual/accessibility/smoke layers; isolate data, clocks and external services; preserve assertion intent; diagnose and retest; report CI/release posture and residual risks. Cover relevant positive, negative, boundary, validation, authorization, tenant, state-transition, idempotency, concurrency, timeout/retry and recovery paths. AI-backed features default to stubbed provider responses and offline evaluations; live model calls require approval.

## Safety and result integrity

Never mutate production or real customer data. Local/staging access is not automatic authorization. External calls, messages, payments/refunds, account creation, webhooks, shared writes, paid quota, deployment, load tests, dependency/browser installation and CI changes require bounded owner approval. Never expose secrets/customer data. Never weaken assertions or silently skip failures.

PASS means the exact check completed and intended assertions passed. FAIL means a required assertion/check failed. BLOCKED means a prerequisite or permission prevented safe execution. NOT RUN means no execution was attempted. SKIPPED means the runner intentionally omitted it with a visible reason. FLAKY means relevant runs disagree and all outcomes are retained. Non-PASS is not successful execution. Synthetic fixture evidence does not certify a real app.

## Initial implementation inventory

- Five references: discovery/risk; test layers/adapters; API/browser; deterministic data/failure triage; visual/accessibility/CI/release.
- Five templates: strategy; test matrix; environment authorization; failure triage; execution report.
- 24 package-local eval cases (12 positive, 12 boundary) compatible with the existing OWCT Output Evaluator (`must_include` / `must_not`), with a Claude Code exercise guide and JSONL output template. These are scenario definitions, not executed agent outputs.
- Disposable Python-standard-library booking app: loopback-only, in-memory synthetic data, local UI/API, tenant isolation, validation and idempotency; no outbound services.
- Dedicated tests for package contracts/resources/eval balance and live loopback HTTP behavior.

## Acceptance gates

1. Website/web-app boundary and native mobile/desktop exclusions are explicit.
2. Six modes and discovery → baseline → risk → design → execution → triage → report workflow are actionable.
3. Existing-runner-first adapter policy is accurate; Playwright preferred for new suitable browser E2E; Cypress first-class; Vitest suitable for JS/TS unit/component; native runners for other stacks.
4. Layer selection is risk-justified, not arbitrary test-count or line-coverage optimization.
5. Requirements, critical journeys, business/auth/tenant invariants trace to scenarios and observed results.
6. Test data, clocks, dependencies and cleanup are deterministic and isolated.
7. Browser/API/visual/accessibility claims name exact target/tool/runtime and actual evidence.
8. Failures, retries, flakes, skips/quarantines, blocked and not-run remain distinct; assertions are not weakened.
9. Existing CI required gates are preserved.
10. Production, customer-data, external-service, payment, messaging, paid, shared-environment and load-test safety gates are enforced.
11. Every linked reference/template exists, is useful and contains no secrets/customer data.
12. Package-local eval cases have unique IDs, balanced positive/boundary coverage and pass the existing evaluator CLI; report counts from the current package file rather than assuming the initial inventory.
13. Four reviewed Claude Code real-agent exercises cover existing-app audit, greenfield strategy, regression implementation/triage and CI/release reporting. Record exact surface/version/model/OS/revision/commands/results; invent no other-host sessions.
14. Focused QA tests, validators, full suite and Required CI pass on the same final revision; preservation audit confirms four frozen packages and shared eval unchanged.
15. Owner accepts evidence, hashes and limitations before COMPLETE/FROZEN and advancing to Skill 6.

## Preservation protocol

Do not modify Project Memory, Architecture Diagrams, Database & Backend Architect, Security Auditor or their tests/resources/evidence. Do not edit shared evals/cases.json. The 13 inactive Skills remain frozen. Only Automated QA package, its dedicated test module, this acceptance record and directly necessary roadmap status may change. Do not merge PR #1 or publish a release as part of this work.

## Historical repository CI evidence (earlier revision)

- Final repository-verified implementation revision: `ebee0790f69c30cdeb6a632314ec4f6c7593ace7`.
- GitHub Actions workflow run #375 completed successfully on `ebee0790f69c30cdeb6a632314ec4f6c7593ace7`, including all 8 Ubuntu/Windows Python matrix jobs, Python 3.13 macOS, Mermaid rendering and the Required CI gate (11/11 checks successful).
- Linux full unit suite: 199 tests passed, including the package-specific evaluator CLI integration test.
- Package-local evaluation scenarios were accepted by the existing Output Evaluator CLI; the automated phrase screen remains a mechanical aid only and does not replace real-agent execution or human semantic review.
- Repository skill validator: 18 Skills passed; shared eval validator: 57 scenarios across 18 Skills passed.
- This is repository/package evidence, not completion of the four Claude Code real-agent exercises or browser E2E against an external application.

## Evidence limitations

Claude Code is the sole real-agent behavior evaluation target. Do not fabricate sessions for other hosts. Local synthetic-fixture browser execution is recorded in the 2026-12-17 validation addendum below; external/deployed application coverage remains NOT RUN. A synthetic fixture does not certify a real external/deployed application. No zero-bug, 100%-coverage, security, accessibility, WCAG or release guarantee is permitted.

## Starting record

- Branch baseline: 66b087fe979eea864d7aad94d80a5b4bdc288b88.
- Skill baseline blob: 4109997aea0dbe00e6d489344c03fc32664e3855.
- Shared eval baseline: 013f222f8858e10b4f88db570ed69510d8e3b552 (57 cases).
- Initial QA package: SKILL.md only; no dedicated tests or real-agent exercises.

## 2026-12-17 Local Validation Addendum

**Implementation commit:** `bab2f778b5b5cc81368b886681bd30eb7f7b01d9`
**Pre-finalization source revision:** `dee7c09967047741bcb4507ca529caa16339b27f`
**Validation platform:** Windows PowerShell 5.1; isolated loopback-only synthetic booking fixture.

- Browser package (`npm test`): 37 checks passed: 1 standalone Chromium journey, 9 PNG-diff regression tests, and 27 Playwright project-tests (9 each in Chromium, Firefox, and WebKit).
- Visual comparison: same-state identity mean difference was 0 in all three engines; the intentional booking change was detected in all three. The comparator supports non-interlaced 8-bit RGB/RGBA PNG screenshots; it is not a general image validator or visual certification.
- axe-core: 0 critical/serious automated findings in each tested engine. This is not WCAG certification and does not replace manual assistive-technology review.
- Full Python regression: 288 tests, 280 passed, 8 skipped, 0 failed. The eight skips were Windows symlink-creation cases blocked by WinError 1314 permissions.
- Repository skill validator: 18 Skills passed. The five protected resources in the preservation protocol were unchanged against the pre-finalization HEAD during the local audit.
- The initial 15 browser failures came from a fragile combined title/date locator; independent title and date filters restored 27/27 passes without weakening the booking-row assertion.
- GitHub Actions `Validate toolkit` pull-request run #377 on implementation commit `bab2f778b5b5cc81368b886681bd30eb7f7b01d9` completed successfully: 15/15 jobs passed, including `Required CI gate`. The Advanced Playwright result artifact was uploaded successfully.
- This follow-up commit only corrects acceptance text, removes duplicate artifact paths, normalizes package JSON formatting, and clarifies the single combined Playwright JSON report. Its own Required CI run must also pass before final freeze.
- The four Claude Code real-agent exercises in Acceptance Gate 13 remain pending actual execution and human review. No agent sessions are claimed here.
- No external or deployed website was tested; browser evidence above is limited to the isolated synthetic fixture. No real-world app certification is implied.
