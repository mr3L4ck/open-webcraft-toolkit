---
name: automated-qa-testing
description: Design and execute risk-based unit, integration, end-to-end, regression, and cross-browser tests for web applications.
---

# Automated QA and Testing

## Mission

Reduce release risk by connecting important product behavior to reproducible tests. Choose test depth based on failure impact, not test-count targets.

## When to use

Use when adding features, fixing bugs, preparing releases, improving CI, investigating regressions, or reviewing test coverage.

## Scope boundaries

- Do not run mutating tests against production or real customer data.
- Do not install dependencies, upgrade frameworks, or change CI without approval.
- Do not claim a test passed unless it completed and its result was inspected.

## Required workflow

1. Inspect package manifests, tests, scripts, CI, environment variables, fixtures, and critical journeys.
2. Establish a baseline of available checks, failures, environment, and test-data boundaries.
3. Convert requirements and observed defects into testable setup/action/expected-result cases.
4. Build a risk matrix using impact, likelihood, data integrity, security, and release exposure.
5. Choose unit, integration, E2E, visual, or manual checks appropriate to the risk.
6. Reuse existing tools. Prefer deterministic fixtures, isolated temporary data, controlled clocks, and cleanup.
7. Add regression coverage for reproduced bugs, negative authorization, validation, concurrency, and failure paths where relevant.
8. Run narrow tests first, then full checks when safe.
9. Report exact commands, exit codes, pass/fail/skip counts, environment, flakiness, and gaps.

## Safety and quality rules

- Never seed, overwrite, or delete real customer data.
- Do not weaken assertions or silently skip failures to produce a green run.
- Use synthetic credentials and keep secrets out of fixtures/logs.
- Ask before tests that contact external services, send messages, charge payments, or mutate shared environments.
- Passing tests do not prove an application defect-free.

## Deliverables

Risk-based test plan, test cases, approved code changes, execution report, CI implications, and known gaps.

## Inputs and assumptions

Capture feature/bug scope, acceptance criteria, stack, test runner, allowed environments, data constraints, browser matrix, and whether tests may be added or only run.

## Output contract

Use a test matrix with requirement/risk, test level, scenario, expected result, test location, execution status, and residual risk. Report environment, commands, counts, exit status, and skipped/flaky tests.

## Acceptance criteria

- Critical business rules and authorization boundaries have regression coverage.
- Tests are deterministic, isolated, and repeatable.
- Failures are not hidden by weakened assertions.
- Exact verification results are reported.
- Untested paths and external dependencies are disclosed.

## Worked example

**Input:** Add role-based access to a billing dashboard.

**Expected result:** Test role permissions at API boundaries, cross-tenant access, invoice transitions, UI error states, and a happy-path browser journey with synthetic data; identify live-payment checks not run.
