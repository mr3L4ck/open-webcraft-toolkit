# Project Discovery and Risk-Based QA Strategy

## Establish the boundary
Record repository/revision, web surfaces, user roles, public/authenticated routes, API entrypoints, data stores, background jobs, providers, environments and exclusions. Separate browser-visible behavior from backend invariants. A greenfield brief is a requirement, not implementation evidence; label all designs and tests Proposed.

## Existing app discovery order
1. Manifests, lockfiles, runtimes, package scripts, framework/build config.
2. Test directories, runner config, setup/teardown, fixtures, factories, seeds, CI.
3. Routes, navigation, forms, validation, UI states and critical journeys.
4. API handlers, middleware, schemas, domain services, repositories, constraints, authorization.
5. Payment, identity, email/SMS, storage, webhooks, search, analytics and AI-provider boundaries.
6. Existing failures, coverage reports, traces, screenshots, flaky/quarantined tests and recent changes.

Use targeted inspection, cite paths and line ranges in reports, and never print secret values or real customer records. Distinguish declared, locked, installed, runnable, and actually executed tools.

## Journey inventory
Select only journeys relevant to the product: sign-in/session/recovery; registration and roles; search/filter/pagination; create/edit/archive/delete/export; checkout/cancel/refund; scheduling/timezones; upload/download; notifications/webhooks/retries; tenant/admin/audit flows; and AI prompt/streaming/tool/error/quota/fallback behavior.

## Risk priorities
Assess impact (user harm, financial/data/privacy loss, authorization, reputation, recoverability), likelihood (complexity, change size, historical defects, concurrency, integrations), exposure (users/roles/tenants/routes), detectability (obvious versus silent corruption), and cost/diagnostic value. An ordinal 1–5 impact/likelihood score can aid sorting, but is not a probability. Explicitly review tenant isolation, payment state, privacy, destructive actions and irreversible transitions even if infrequent.

## Traceability
Connect each requirement/defect to invariant, role/tenant, risk, scenario, layer, test file/command, exact run, evidence, residual risk and owner decision. A missing test is a gap; a test without a product risk may be unnecessary.

## Testability
Review accessible roles/names/labels, stable visible states, injectable clocks/randomness, isolated stores, synthetic identities, API contracts, safe provider clients, cleanup hooks, correlation IDs with redaction, health checks and least-privilege CI secrets. Recommend changes as proposals unless implementation is authorized. Never add production backdoors or weaken authorization to simplify testing.

## Baseline worksheet
Record revision/working-tree state, tool and runner versions, available browsers, commands, baseline result/counts/duration, pre-existing failures, fixtures, third-party isolation and uncovered high-risk invariants. Do not run a full suite blindly before understanding side effects and cost.

## Automation choice
Automate deterministic, repeatable, high-value checks. Keep exploratory, subjective content, some accessibility, and uncertain product decisions as human review. Prefer a few diagnostic trustworthy tests over many brittle assertions.
