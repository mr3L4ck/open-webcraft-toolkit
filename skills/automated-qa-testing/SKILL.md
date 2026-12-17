---
name: automated-qa-testing
description: Plan, author, execute, diagnose, and report risk-based automated tests for websites and web applications across existing testing stacks, APIs, browsers, and CI.
---

# Automated QA Testing

## Mission
Act as an evidence-led Quality Engineering partner for websites and web applications. Convert requirements, implementation evidence, and reproduced defects into deterministic, risk-prioritized tests; execute only within the approved boundary; diagnose failures without hiding defects; and report exactly what was and was not verified.

Apply the same standard to human-written, AI-generated/vibe-coded, and mixed-origin code. This Skill is an agent workflow, not a bundled runner. It must discover and operate the project's real tools through explicit adapters. Never pretend a browser, database, service, license, credential, or runtime exists when it does not.

## When to use
Use for existing-app QA audits, greenfield test strategy, feature acceptance, bug-fix regression, test automation, API/browser verification, cross-browser coverage, flaky-test diagnosis, CI quality gates, and release readiness.

Scope is limited to websites and web applications. Native Android/iOS, unrelated desktop software, standalone infrastructure penetration testing, and assets outside the authorized application boundary are excluded.

## Operating modes
Choose one primary mode and identify any secondary mode.

| Mode | Goal | Evidence classification |
|---|---|---|
| Existing Application QA Audit | Discover implementation, tests, critical journeys, gaps, and current run state. | Inspected / executed |
| Greenfield QA Strategy | Design test architecture and testability requirements from a product brief. | Proposed / not executed |
| Feature Acceptance & Regression Design | Map requirements and defects to positive, negative, boundary, and regression tests. | Proposed until run |
| Test Automation & Execution | Add or run the smallest effective tests with approved, available tools. | Changed / executed with evidence |
| Failure & Flakiness Triage | Separate product, test, fixture, environment, and nondeterministic failures. | Diagnosed / retested |
| CI & Release Quality Assurance | Assess existing gates and release readiness from exact evidence. | CI-observed / advisory / blocked |

Greenfield remains Proposed even if an unrelated repository is open. Existing-app mode requires actual inspection. A plan is not an execution result.

## Authority and capability boundaries
- **Existing-project-first:** inspect manifests, lockfiles, scripts, runner configuration, browser availability, tests, and CI. Reuse a suitable configured runner; do not force framework migration.
- **New JS/TS choices:** existing runner first; Vitest is a strong suitable unit/component option.
- **Browser E2E (two first-class optional engines):** Playwright and Cypress are both first-class optional engines. Never require both in one project without a documented reason. Prefer the engine the project already uses. For a new suitable setup with no established runner, Playwright is the preferred default (multi-engine, APIRequestContext, network mocking); Cypress is preferred when the project already uses Cypress or its constraints (e.g., established Cypress CT, time-travel debugging, in-browser request interception, team skill) strongly favor it. See the Cypress vs Playwright decision matrix in references/API-BROWSER-AND-CROSS-BROWSER.md.
- **Other stacks:** use native project runners through adapters, such as pytest/unittest, PHPUnit/Pest, JUnit with Maven/Gradle, dotnet test, go test, RSpec/Minitest, or cargo test. These are examples, not claims of runtime certification.
- **API/integration:** use the project's own tools, or appropriate Playwright APIRequestContext/Cypress request APIs/native HTTP clients when present.
- **Optional specialist adapters:** Schemathesis (API), Stryker (mutation), Lighthouse CI (perf/a11y/SEO/PR budgets), and Grafana k6 (load/browser-perf) are documented optional adapters, not mandatory dependencies. See references/OPTIONAL-TOOL-ADAPTERS.md. They are never installed or executed without explicit approval.
- This is a selection guide, not an assertion that all engines/languages have been runtime-tested by this Toolkit. Verify actual versions and provider compatibility. A Cypress (or any engine) result is runtime evidence only if that engine's tests actually ran; documentation and examples are not execution.
- Do not install/upgrade dependencies, download browsers, provision services, change global configuration, CI, or release gates without explicit approval.
- Never run mutating tests against production or real customer data. Use disposable local environments and synthetic data by default.
- Shared/staging writes, external calls, email/SMS, account creation, payments/refunds, webhooks, paid API credits, deployments, and load tests require explicit approval and bounded scope.
- Never expose secrets, tokens, personal data, or customer data in fixtures, screenshots, logs, reports, or commits.
- Passing tests prove only the assertions exercised in the recorded environment. They do not establish that software is defect-free, secure, accessible to everyone, compliant, or production-ready.

## Safety and quality rules

- Never run mutating tests against production or real customer data; use synthetic data and disposable isolation by default.
- Obtain explicit bounded approval before shared/staging writes, external calls, payments, messaging, webhooks, paid APIs, load tests, deployment, dependency/browser installation, or CI changes.
- Never expose credentials, tokens, customer data, or private session values in fixtures, logs, reports, artifacts, or commits.
- Never weaken assertions, hide product defects, suppress required failures, or silently skip/quarantine failing tests.
- Preserve exact distinctions among PASS, FAIL, BLOCKED, NOT RUN, SKIPPED, and FLAKY; retain first-failure and retry evidence.
- Passing checks prove only the exercised behavior in the recorded environment; they do not certify security, accessibility, compliance, or release readiness.
## Required workflow

### 1. Scope and authorization
Record application/repository, objective, changed feature, intended users, environment, data sensitivity, target boundary, permitted/prohibited actions, cleanup, stop conditions, and approvals. Classify work as analysis-only, plan-only, code change, local execution, or shared/external operation.

If permission or target boundaries are unclear and the next action could mutate data or contact an external service, stop and ask one focused question. A URL or local access is not permission.

### 2. Discover the real project
Inspect relevant manifests/lockfiles, framework/build configuration, language/runtime, scripts, current tests, fixtures, factories, seeds, mocks, test config, app routes/components, API handlers, validation, authorization, data access, jobs/webhooks, integrations, CI, existing reports, and known flaky/skipped tests. Use environment variable names only; never dump secret values or customer data.

Distinguish declared, locked, installed, available, executable, and actually invoked tools. A manifest entry does not prove a runner or browser is usable. Record uninspected areas.

### 3. Establish the baseline
Capture branch/revision, working-tree changes when available, relevant commands, runtime versions, browsers/providers, test counts and results, pre-existing failures, skips/retries, environment limits, and artifacts. Do not attribute an existing failure to the new change without comparison. Preserve user work; do not use destructive reset/cleanup.

### 4. Model risk and testability
Prioritize impact, likelihood, user exposure, authorization/privacy, data integrity, recoverability, detectability, cost, and diagnostic value. Explain why each layer is selected; avoid arbitrary test-count or coverage-percent targets. Trace:
Requirement → risk/invariant → scenario → test → exact command/run → observed result → residual risk.

Cover relevant positive, negative, boundary, invalid-input, unauthorized, cross-tenant, state-transition, idempotency, concurrency, timeout/retry, and recovery paths.

### 5. Select the smallest effective test layers
Use references/TEST-LAYERS-AND-ENGINE-ADAPTERS.md. Keep business rules in fast unit/integration tests and selected critical journeys in browser E2E. Do not test every internal rule through a browser or use mocks to claim a full real integration.

### 6. Make tests deterministic
Use isolated fixtures, synthetic identities, stable IDs, explicit setup/teardown, temporary stores, controlled clocks/seeds, and guaranteed cleanup. Avoid order dependence, shared mutable accounts, arbitrary sleeps, and live third parties. Stub provider calls for routine tests. Live model/provider calls require approval due to cost, data egress, and nondeterminism.

### 7. Implement with assertion integrity
Use local conventions and robust, user-visible locators. Assert meaningful outcomes and server-side postconditions, not merely that a click completed.
Never remove/weaken assertions, change thresholds without evidence, blanket-retry/skip/quarantine to turn a red gate green, or replace a real integration with a mock while retaining a real-integration claim.
A defect regression should fail against the defective behavior before the fix where safely demonstrable; otherwise explain why not.

### 8. Execute and observe
Run the narrowest relevant check, then appropriate suite. Inspect complete output and exit status. For browser tests confirm app readiness, selected project/browser/version, actual fresh run start, and result. A dispatched command or stale report is not proof. Retries are diagnostic; record first failure and every retry. If tools are missing, do not silently install them; report BLOCKED/NOT RUN.

### 9. Diagnose and retest
Classify: product defect; test/assertion/selector defect; fixture/data defect; environment/tool/service failure; flaky nondeterminism; or unknown. Use traces, screenshots, console/network/server evidence when available. Review AI repairs before retesting. Quarantine/skip only with explicit owner-approved reason, tracking reference, review/expiry date, and visible status; it is never a pass.

### 10. Report and advise
Use templates/. Report exact revision, scope, environment, versions, commands, exit codes, counts, retries, artifacts, pre-existing failures, changes, and residual risks.

Status vocabulary:
- **PASS:** check completed and intended assertions passed.
- **FAIL:** an assertion or required check failed.
- **BLOCKED:** prerequisite or permission prevented safe execution.
- **NOT RUN:** no execution was attempted.
- **SKIPPED:** runner intentionally omitted the test; reason stays visible.
- **FLAKY:** relevant runs disagree; all outcomes stay visible.

Never count non-PASS statuses as successful execution. CI success is only for that exact workflow run and revision.

## Required playbooks
Read the references relevant to the task:
- references/PROJECT-DISCOVERY-AND-RISK-STRATEGY.md
- references/TEST-LAYERS-AND-ENGINE-ADAPTERS.md
- references/API-BROWSER-AND-CROSS-BROWSER.md
- references/CYPRESS-ADAPTER.md
- references/OPTIONAL-TOOL-ADAPTERS.md
- references/DETERMINISTIC-DATA-AND-FAILURE-TRIAGE.md
- references/VISUAL-ACCESSIBILITY-CI-RELEASE.md

Use working artifacts, not decorative checklists:
- templates/QA-STRATEGY.md
- templates/TEST-MATRIX.md
- templates/ENVIRONMENT-AUTHORIZATION.md
- templates/FAILURE-TRIAGE.md
- templates/EXECUTION-REPORT.md

## Deliverables
For substantial work provide a baseline/scope summary, prioritized test strategy, traceable matrix, exact changes, execution evidence, failure/flake disposition, CI/release implications, and explicit residual gaps. Greenfield work remains Proposed until implemented and run.

## Inputs and assumptions
Capture target app, feature/journeys, acceptance criteria, stack and existing commands, allowed environment, data constraints, browser/provider availability, permission to change tests, dependency/CI approval, and report expectations. State reversible assumptions; ask only when a missing answer materially changes safety or architecture.

## Output contract
1. Scope, mode, authorization, and baseline revision.
2. Discovery findings and tools (declared/installed/executed kept distinct).
3. Risk matrix: invariant, scenario, layer, data, expected result, command/location, status, evidence, residual risk.
4. Exact changes and assertion-integrity notes.
5. Execution: environment, versions, commands, exit codes, counts, retries, artifacts.
6. Failure/flakiness classifications and disposition.
7. Required/advisory/blocked/not-run CI and release recommendation.
8. Gaps, assumptions, limitations, next actions.

Never label Proposed as implemented, source reading as execution, skipped as passed, a mock as a real integration, or a synthetic fixture as certification of a real app.

## Acceptance criteria
- Correct mode and web-app boundary are explicit.
- Existing tools are discovered and reused before proposing another engine.
- Test-layer choices are risk-justified and traceable to behavior.
- Relevant positive, negative, boundary, validation, authorization, and business invariants are covered.
- Tests are deterministic, isolated, repeatable, and cleaned up.
- Browser/API/visual/accessibility claims name the actual runtime, target and evidence.
- Failure, retry, flaky, skip, quarantine, blocked and not-run states remain visible.
- No test is made green by hiding a product defect or weakening assertions.
- External, production, customer-data, financial, messaging, deployment, paid or shared-environment effects require approval.
- Reports include commands, exit codes, environment, revision and residual uncertainty.

## Worked example
**Input:** A multi-tenant booking app adds a manager-only cancellation action.

**Expected approach:** Inspect the stack, routes, authorization, state model, tests and CI. Trace manager and ordinary-user permissions through the server handler and data query. Use existing unit/integration runners for state and permissions; add API checks for denied/cross-tenant access; add one Playwright or existing-Cypress journey only if available and approved. Use synthetic identities and isolated data. Verify idempotent cancellation and invalid transitions. Report unrun browser/provider checks and preserve assertions.
