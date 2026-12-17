# Proposed Greenfield QA Strategy — Multi-Tenant Booking SaaS

## Status and evidence classification

**PROPOSED — NOT EXECUTED.** This is the Greenfield QA Strategy exercise (Exercise B of
REAL-AGENT-TEST-GUIDE.md). Nothing in this document has been implemented, run, or
installed. It is a design from a product brief; all layers, fixtures, gates, and
exit criteria are Proposed until built and executed in a real project. A plan is
not an execution result, and this document is not evidence about any deployed app.

Inputs: a new multi-tenant booking SaaS with customer/manager roles,
create/edit/cancel of bookings, tenant-scoped records, duplicate prevention,
timezone-aware reminders, a manager dashboard, and an email provider. The brief
contains no runner, CI, or browser availability facts, so every tool choice is
an adapter proposal, not a discovered fact.

## 1. Test architecture (existing-runner-first; engine comparison)

Decision rule from TEST-LAYERS-AND-ENGINE-ADAPTERS.md: reuse the project's
configured runner before adding any new engine. The brief declares none, so the
proposal assumes the most likely starting point and marks each step Proposed:

- **Unit/integration: Vitest** (Proposed). If the SaaS is a new JS/TS app,
  Vitest is a strong default for business rules: booking state machine,
  validation, idempotency, tenant scoping, reminder scheduling with injected
  clocks. If the project is Python/Java/Go, use the native runner
  (pytest/unittest, JUnit, go test) instead — do not force a JS toolchain.
- **Browser E2E: Playwright** (Proposed, preferred when no suitable framework
  exists). **Cypress** is the first-class alternative and preferred when the
  team has an established Cypress setup. Both require an owner-approved
  installation; neither is assumed present.
- **Existing runner wins:** if discovery finds a configured Jest, pytest, or
  Playwright project, adopt it; this comparison table stops being the choice.

| Layer | Proposed tool | What it owns | Not owned |
|---|---|---|---|
| Unit | Vitest / native runner | Booking state machine, duplicate prevention, validation, tenant-scope rules | |
| Integration | Same runner + isolated DB/schema | API auth, tenant isolation, idempotency, reminder enqueue | Provider quality |
| API/contract | Native HTTP runner or Playwright APIRequestContext | Status/error contracts, cross-tenant denial, payload replay | Deployed-backend proof |
| Browser E2E | Playwright (or established Cypress) | One critical journey per role: sign-in → create → edit → cancel; manager dashboard | Every business-rule permutation |
| Email provider | Stubbed provider client in unit/integration; approved sandbox for one integration check | Stub contract handling, retry behavior | Real provider deliverability |
| Visual | Screenshot comparator with approved baselines | Approved rendering differences only | |
| Accessibility | Scanner + manual keyboard/AT review | Detectable subset | WCAG certification |

## 2. Testability requirements (Proposed)

- Least-privilege test identities per tenant (synthetic, generated, never
  reused across tenants); no production customer data in fixtures.
- Injectable clock for reminders (DST boundaries and timezone instant fixes
  recorded); no arbitrary sleeps — wait on observable state.
- Isolated stores per test (dedicated schema/namespace or transaction
  rollback); guaranteed teardown; idempotent setup.
- Stub email/SMS/payment/webhook clients by default; one approved-sandbox
  integration check per provider per release, gated on explicit approval
  (cost + data egress).
- Deterministic IDs and stable locators (accessible names, test ids) so
  browser tests do not couple to internal markup.
- Health/readiness endpoint so E2E waits for app readiness instead of
  sleeping.

## 3. Authorization matrix (Proposed)

| Action | Unauth | Customer (tenant X) | Manager (tenant X) | Admin / other tenant |
|---|---|---|---|---|
| List own tenant bookings | 401 | 200, tenant-scoped | 200, tenant-scoped | 403/404 cross-tenant |
| Create booking | 401 | 201/422 | 201/422 | 403 or tenant-scoped 201 (owner-defined) |
| Edit booking | 401 | 200 own tenant, state-gated | 200 tenant-scoped | 403 cross-tenant |
| Cancel booking | 401 | 200 if role-allowed + valid state | 200, idempotent | 403 cross-tenant |
| Dashboard | 401 | 403 | 200 tenant-scoped | 403 cross-tenant |
| Duplicate-creation replay | 401 | 200 original record | 200 original record | tenant-scoped key (owner-defined) |

Each row becomes a test: allowed path, denied path, and — for writes — a
server-side postcondition assertion (status 2xx alone is weak evidence).

## 4. Business invariants to test (Proposed)

1. Tenant isolation: no identity can read or mutate another tenant's records
   (list, read-by-id, cancel, dashboard aggregate).
2. Role gating: customer vs manager actions enforced server-side, not in UI.
3. State machine: create → (edit) → cancel with no invalid transitions
   (cancel of confirmed-then-cancelled is idempotent, not an error loop).
4. Duplicate prevention: same client key + payload replays the original;
   same key + different payload is rejected; keys are tenant-scoped.
5. Data integrity: required/length/format validation at the boundary; stored
   values normalized, raw input not persisted.
6. Timezone-aware reminders: fire exactly once at the tenant-correct local
   time, including DST boundaries; controlled clock in tests.
7. Email provider failures: retry with backoff, no duplicate reminders,
   no secrets in logs/fixtures.

## 5. Fixtures and data (Proposed)

- Synthetic tenants A/B/C generated per run; unique booking IDs; stable
  seeds where property-based tests are used (record seed on failure).
- Controlled clock fixtures for reminder tests (fixed instant + timezone,
  plus DST-crossing instant).
- Stubs for the email provider returning canned success/failure/throttle
  responses; sandbox integration check uses approved test credentials only.

## 6. CI stages (Proposed — no CI is created or modified by this document)

1. PR fast: type/build + unit (minutes; blocks merge).
2. PR integration: API/contract + one critical journey E2E in a single
   browser (Chromium-first; matrix expansion only with capacity evidence).
3. Scheduled: full browser matrix, visual, accessibility, heavier load
   (approved rate/stop plan).
4. Pre-release: regression + approved provider sandbox checks.
5. Post-deploy smoke: read-only health checks only.

Classification of gates (required/advisory/blocked) is set by the owner at
creation time; this strategy proposes, never silently adds allow-failure or
weakens a gate.

## 7. Exit criteria for the release candidate (Proposed)

- All invariant tests (section 4) green at a recorded revision and environment.
- At least one critical journey E2E green with recorded browser/engine/OS/
  viewport; unrun browsers reported as NOT RUN, not inferred.
- No quarantined failures without owner-approved reason, tracking reference,
  and review date; skipped/quarantined checks are never counted as passes.
- Provider checks: sandbox run green or explicitly waived with recorded cost/
  egress rationale.
- Flakes: all first-failure + retry evidence retained; a flaky test is not
  "passed" by retry.

## Residual gaps (honest limits)

- No code, runner, browser, or provider was installed or executed for this
  document; every tool line is Proposed, not runtime evidence.
- Provider selection (Playwright vs Cypress) remains open until project
  discovery; the brief does not declare an existing stack.
- Cost, data-egress, and sandbox approvals for live provider checks are
  outstanding; they require explicit owner approval before any live call.
