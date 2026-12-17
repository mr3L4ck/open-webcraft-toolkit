# Test Layers and Engine Adapters

Always inspect project manifests, lockfiles, scripts, runner config, CI and existing tests before selecting a tool. Existing suitable setup wins.

| Layer | Evidence provided | Typical adapter | Common misuse |
|---|---|---|---|
| Static/type/build | Syntax, types, build/lint constraints | Existing compiler/linter/type-check/build | Claiming user behavior was tested |
| Unit | Isolated function/domain rule | Native runner; Vitest/Jest for JS/TS | Mocking away every integration boundary |
| Component | UI component behavior in supported environment | Existing component runner; Vitest Browser, Cypress CT, supported Playwright CT | Testing internals rather than behavior |
| Integration | Selected modules/services working together | Native runner, isolated test DB/local service | Calling a mocked unit test a full system test |
| API/contract | Endpoint schema, auth, status/error and compatibility | Native HTTP runner; Playwright APIRequestContext; Cypress request | Claiming stubbed responses prove deployed backend |
| Browser E2E | Critical journey through a running app | Playwright or Cypress | Using browser tests for every business-rule permutation |
| Visual | Approved rendering differences | Existing screenshot comparator or visual platform | Blindly accepting new snapshots |
| Accessibility | Detectable issues plus manual/AT review | Configured axe/browser scanner and manual review | Claiming scan proves WCAG conformance |
| Smoke | Minimal health/critical checks | Existing fast API/browser checks | Calling smoke a full regression |
| Load/perf budget (optional) | Controlled load + perf/UX budgets | Optional adapters: Grafana k6, Lighthouse CI | Running unbounded load against shared env |
| Mutation (optional) | Assertion-quality signal | Optional adapter: Stryker | Treating a high mutation score as correctness proof |

## Adapter selection
1. Reuse current project runner if suitable. Do not replace working tools for consistency.
2. For new JS/TS unit/component work, retain established runner; Vitest is a strong option when compatible, Jest/other native choice remains valid.
3. For new browser E2E, Playwright is preferred when no suitable framework exists, the app supports it, and owner approves setup. Cypress is first-class and preferred for established Cypress projects or a better-fit workflow.
4. For other stacks use the native configured runner: pytest/unittest; PHPUnit/Pest; JUnit via Maven/Gradle; dotnet test; go test; RSpec/Minitest; cargo test. Examples are not assertions that a command exists—inspect project scripts.
5. If no runner exists, report the gap and propose minimal setup; do not install without approval.

## Tool notes
**Vitest:** JS/TS unit tests, mocks, fake timers, seeded tests, supported DOM/component and Browser Mode. Browser Mode needs a configured provider/browser; a simulated DOM is not a native browser. Check installed version/provider compatibility.

**Playwright:** browser journeys, projects, web-first assertions, fixtures, traces, screenshots, route/HAR mocks and APIRequestContext. Chromium/Firefox/WebKit are tested only if installed, selected, and executed.

**Cypress:** established E2E/component projects, interactive debugging, command log/time-travel and request interception. Browser and component support depend on installed Cypress version, browser, framework and bundler. Do not overstate experimental WebKit support.
- Cypress E2E and Component Testing run in-browser; use `cy.request()` for API checks and `cy.intercept()` for network mocking (see references/CYPRESS-ADAPTER.md).
- Cypress WebKit support is EXPERIMENTAL and is not stable Safari certification.
- A Cypress result counts as runtime evidence only if a real Cypress test was executed; documentation/examples are not execution.
- Never force both Playwright and Cypress into one project without a documented reason; reuse an established runner first.

## Browser engine selection: Cypress vs Playwright
Apply in order; the first matching rule wins.
1. **Existing runner wins.** If the project already configures and runs Cypress, reuse it. If it already configures and runs Playwright, reuse it.
2. **No established browser runner → prefer Playwright** for a new suitable web project: multi-engine (Chromium/Firefox/WebKit) in one tool, `APIRequestContext`, network routing, and parallel projects. Owner approval still required for install/browser download.
3. **Prefer Cypress** when the project already uses Cypress, or constraints strongly favor it: an established Cypress Component Testing suite, time-travel/command-log debugging in-browser, `cy.intercept()` request mocking that matches the team's workflow, or team skill and maintenance ownership.
4. **Mixed stacks** keep the existing engine for its domain; do not add a second browser framework to a project that does not need one. Record a concrete reason if both are ever justified.
5. Record the executed engine, version, browser, OS, and project config for every run; an engine that is present but not executed is BLOCKED/NOT RUN, not PASS.

## Integrity and coverage
Do not add duplicate frameworks without a concrete reason. Record compatibility, CI/browser cost, maintenance and migration impact. Coverage is diagnostic: line percentage can hide missing business assertions. State denominator, exclusions and exact generation run. The package's portability guidance is not runtime certification of every adapter.
