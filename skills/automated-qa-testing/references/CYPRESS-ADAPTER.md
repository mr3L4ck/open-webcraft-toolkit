# Cypress Adapter — First-Class Optional Engine

Cypress is a first-class optional browser engine, on par with Playwright. It is
never forced into a project that does not need it: reuse an established runner
first (see the selection matrix in TEST-LAYERS-AND-ENGINE-ADAPTERS.md). This
adapter describes how to use Cypress for E2E, component, API, and
interception/mocking work, and the safety limits of each.

**Status rule:** a Cypress result is runtime evidence only if a real Cypress
test actually ran and is inspected. Documentation, examples, and
`cypress verify` are not execution. A present-but-unexecuted engine is
BLOCKED or NOT RUN, never PASS.

## When to reach for Cypress
- The project already runs Cypress (reuse; do not add a second browser
  framework).
- Time-travel/command-log debugging inside the browser is a strong workflow fit.
- `cy.intercept()` request mocking matches how the team already structures
  request boundaries.
- An established Cypress Component Testing suite exists and should be extended.

## E2E authoring and execution
- Run against a disposable/local app on loopback with a readiness wait (a
  `baseUrl` + a health check or a fixture that the test controls). Use synthetic
  identities and known data.
- Interact through user-facing controls; wait for observable state, never fixed
  sleeps. Prefer `cy.get(...).should('be.visible')` and `.invoke('val')`
  assertions over `cy.wait(1000)`.
- Assert meaningful outcomes and server-side postconditions (e.g., a created
  record is queryable via `cy.request`), not only that a click happened.
- `cypress e2e` is the runner. Record the exact spec, browser, version, OS, and
  project config for every run.

```js
// Cypress E2E example (loopback fixture, synthetic data, no real browser
// execution until `cypress run` is actually invoked and inspected).
describe('booking journey', () => {
  it('creates and lists a booking', () => {
    cy.request('/api/health').then((r) => expect(r.status).to.eq(200)); // readiness
    cy.get('#identity').select('demo-tenant-a-owner');
    cy.get('#title').type('Cypress regression booking');
    cy.get('#booking-date').type('2027-03-02');
    cy.get('#booking-form button[type="submit"]').click();
    cy.get('#bookings li').contains('Cypress regression booking — 2027-03-02').should('be.visible');
    // Server postcondition, not just a click:
    cy.request('/api/bookings', { headers: { Authorization: 'Bearer demo-tenant-a-owner' } })
      .then((r) => { expect(r.status).to.eq(200);
        expect(r.body.bookings.some((b) => b.title === 'Cypress regression booking')).to.be.true; });
  });
});
```

## Component Testing
- Cypress Component Testing renders components in an isolated test harness;
  availability depends on the installed Cypress version, the framework
  (React/Vue/Svelte/etc.), and the project's bundler (webpack/Vite/esbuild).
  Inspect the project's config before claiming it works.
- Test behavior (props, events, rendered state), not internal implementation.
- Do not use component tests to assert full application integration.

## API testing with cy.request()
- Use `cy.request` for endpoint contract checks: status, schema, auth, and
  error behavior, mirroring the API layer of TEST-LAYERS-AND-ENGINE-ADAPTERS.md.
- `cy.request` runs in the Node context (outside the browser); it is a real
  HTTP call, not an intercepted mock. A mocked/stubbed response does not prove
  a deployed backend.
- Assert response bodies and server postconditions, not just 2xx.

## Network interception and mocking with cy.intercept()
- `cy.intercept` mocks/overrides requests and responses for deterministic edge
  cases (rate-limit, auth failure, provider error) without hitting a live
  third party.
- Clearly label which boundaries are mocked vs. real. Keep at least one
  real-local-server integration check alongside stubs; do not replace a real
  integration with a mock and keep a real-integration claim.
- Prefer stable aliases (`cy.intercept('POST','/api/bookings').as('create')`)
  over arbitrary waits.

## Deterministic fixtures, session handling, and time control
- Use isolated stores, synthetic identities, stable IDs, and explicit
  setup/teardown (Cypress `beforeEach`/`afterEach`, `cy.session` reuse
  cautiously and only when deterministic).
- For time-dependent logic, prefer injectable clocks / `cy.clock()` or fixed
  test data over live time. Record timezone and locale.
- Avoid shared mutable accounts and order dependence; reset state per spec.

## Command Log, snapshots, debugging, and failure triage
- The Cypress command log and time-travel show each command's DOM snapshot and
  request/response — use them to triage selector vs. product vs. environment
  failures.
- Inspect the command log and snapshots before blaming the product; classify
  (product / test-selector / fixture / environment / flaky) using
  DETERMINISTIC-DATA-AND-FAILURE-TRIAGE.md.
- Screenshot and video on failure (`screenshotOnRunFailure`, `video`); keep
  them privacy-safe (no customer data).

## Retry semantics and flaky prevention
- Cypress retries (config `retries`) are diagnostic, not a pass eraser; record
  the first failure and every retry outcome.
- Never blanket-retry, skip, or quarantine to turn a red gate green. A flaky
  test is investigated (nondeterminism, readiness, shared state, real timing)
  and made deterministic, or quarantined with an owner-approved reason,
  tracking reference, and review/expiry.
- Use web-first-style assertions and `cy.wait('@alias')` over fixed sleeps.

## Browser compatibility and exact limitations
- Chromium and Electron are the primary supported E2E browsers; Firefox and
  WebKit support depend on the installed Cypress version — verify the matrix
  for the exact version before claiming them.
- **Cypress WebKit support is EXPERIMENTAL and is not stable Safari
  certification.** Do not report a WebKit run as "Safari certified."
- Component Testing browser support is narrower than E2E; confirm the installed
  version supports the target framework/browser.
- Record the executed browser, engine version, OS, and project config; report
  only browsers actually executed.

## Engine-selection recap (Cypress vs Playwright)
- Existing runner wins. No established runner → Playwright is the preferred
  default; Cypress when the project already uses it or its constraints favor it.
- Never require both frameworks in one project without a documented reason.
- Full decision matrix: references/TEST-LAYERS-AND-ENGINE-ADAPTERS.md.
