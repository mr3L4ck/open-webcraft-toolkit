# API, Browser, and Cross-Browser Testing

## API and service boundaries
For each endpoint identify method/path, identity/role/tenant, request schema, boundary values, status/response contract, side effects, ownership, idempotency, ordering/concurrency, pagination, timeout and error behavior where relevant. Test allowed and denied calls. For writes, assert server-side postconditions; an HTTP 2xx alone is weak evidence.

Use stubs for deterministic frontend edge cases and provider failures. Retain local integration checks for real application boundaries. Clearly label mocked, stubbed, sandbox and live calls. A local mocked schema does not prove a deployed provider conforms.

## Browser E2E
Select a small set of critical user journeys. Start a disposable/local app and wait for readiness; use synthetic identities and known data; interact through user-facing controls; wait for observable state rather than fixed sleeps; assert visible outcome and important server state; clean up isolated data.

For Playwright, use resilient accessible locators, web-first assertions, isolated fixtures, trace/screenshot on relevant failures, and route/HAR mocks only where appropriate. APIRequestContext can prepare state and verify postconditions. Set worker/shard count based on stability and capacity.

For Cypress, understand query/assertion retry behavior versus one-shot action commands. Use intercept aliases and observable conditions rather than fixed sleeps. Retain real local server integration checks alongside stubs. Inspect the command log and snapshots.

Never blindly accept AI test-healing suggestions. A proposed patch must preserve test intent, reproduce the failure, pass a focused retest, and keep application defects visible. An automatically suggested skip is not a repair.

## Browser matrix
Choose browsers from actual user requirements and CI capacity. For every run record engine, version, OS, viewport, locale/timezone and project config. If only Chromium is installed, report Chromium-only evidence. Do not infer Firefox/WebKit execution from framework support. Mobile emulation is not native Android/iOS coverage.

## Engine selection: Playwright vs Cypress
Cypress and Playwright are both first-class optional browser engines. Decide per project; do not force both unless a concrete, documented reason exists.

| Criterion | Playwright | Cypress |
|---|---|---|
| Default for a new suitable project with no established runner | **Preferred** | Prefer only if its constraints fit |
| Established runner present | Reuse | **Reuse (do not replace)** |
| Multi-browser in one tool (Chromium/Firefox/WebKit) | Yes | Firefox/WebKit depend on version; WebKit is experimental |
| In-browser debugging (command log / time-travel) | Trace viewer (post-run) | **Strong (live command log / time-travel)** |
| Request mocking | `page.route` / route mocks | **`cy.intercept()` (first-class)** |
| API-level calls without a browser | `APIRequestContext` | `cy.request()` (Node context) |
| Component testing | Supported CT (framework-dependent) | **Established CT across supported frameworks/bundlers** |
| Parallelism model | Workers/shards built in | Sharding via CI or third-party runner |
| WebKit guarantee | Experimental in Playwright | **Experimental; not Safari certification** |

Decision order (first match wins): (1) reuse an existing runner; (2) no
established runner → Playwright preferred; (3) project already uses Cypress or
its constraints (established CT, time-travel, `cy.intercept` workflow, team
skill) → Cypress; (4) never require both without a documented reason.
Record the executed engine, version, browser, and OS; a present-but-unrun
engine is BLOCKED/NOT RUN, not PASS.

## Visual and accessibility checks
Visual comparison needs an approved baseline, stable browser/viewport/fonts/locale/time/animations/data, and human review of each changed baseline. A screenshot without comparison is not a visual-regression test.

Accessibility automation detects a subset. Include semantics, names/roles/labels, validation/error association, keyboard/focus, dialogs, contrast, zoom/reflow, reduced motion and assistive-technology journeys where relevant. Report routes/states, tool/version, ruleset, exclusions and manual techniques. A zero-issue automated scan does not certify WCAG conformance.

## Timing
Avoid arbitrary sleeps. Wait for the relevant navigation, response, event, locator state or persisted postcondition. A timeout is a symptom to diagnose, not a reason to raise every timeout.
