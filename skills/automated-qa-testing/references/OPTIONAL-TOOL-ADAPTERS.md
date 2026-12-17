# Optional Tool Adapters

These are OPTIONAL specialist adapters that complement the core browser/API/
unit engine choice. None is a mandatory dependency. None is installed or
executed without explicit owner approval; installation of a new tool or browser
always requires approval. Each adapter states when it is useful, when it is
inappropriate, prerequisites, and safety boundaries.

## 1. Schemathesis — schema-driven API property & stateful testing
**What it does:** generates requests from an OpenAPI/GraphQL (and gRPC)
definition and tests the API against its own contract — request/response schema
conformance, status-code validity, fuzzed payloads, and stateful sequences.
- **Useful:** contract-conformance gaps in a documented API; negative and
  fuzzed input discovery that would be tedious to hand-author; stateful
  transitions (e.g., create → read → update → delete).
- **Inappropriate:** undocumented or loosely-typed endpoints; when the value is
  business-invariant coverage (authorization, tenant isolation), which
  Schemathesis does not model — those need authored API tests.
- **Prerequisites:** an OpenAPI/GraphQL/gRPC document that reflects the live
  API; a reachable target (local/disposable preferred); Schemathesis installed
  (approval).
- **Safety boundary:** run against a disposable/local target by default;
  approval required for shared or external targets. Generated payloads are
  untrusted input — do not treat a schema-mismatch as "the app is broken"
  without confirming against intent.

## 2. Stryker — mutation testing for assertion quality
**What it does:** introduces small mutations into source and checks whether the
existing tests kill them; a high surviving-mutation rate signals weak
assertions.
- **Useful:** verifying that business-rule tests actually assert behavior
  (not just "it ran"); finding test gaps in high-risk logic.
- **Inappropriate:** large codebases without a focused scope (very slow);
  treating a 100% mutation score as proof of correctness (it is a signal, not
  certification).
- **Prerequisites:** an existing test suite to run against; Stryker configured
  for the language; a bounded scope (a module/feature, not the whole repo
  initially).
- **Safety boundary:** mutation testing mutates a scratch copy or in-memory
  source; it does not alter committed code. Run against synthetic/test targets
  only.

## 3. Lighthouse CI — performance, accessibility, SEO, and best-practice budgets
**What it does:** runs Lighthouse on a target and asserts against declarative
budgets (performance score, CLS/LCP, a11y, SEO, best practices) in CI.
- **Useful:** regression-guarding core web-vitals and a11y/SEO signals over
  time; objective performance budgets instead of ad-hoc "feels fast."
- **Inappropriate:** as a substitute for manual/assistive-technology a11y
  review (Lighthouse a11y is a detectable subset, not WCAG certification); on
  non-rendered or auth-gated pages without a stable, disposable setup.
- **Prerequisites:** a renderable target URL (loopback or approved); Lighthouse
  CI toolchain; stable synthetic data and a defined baseline for budgets.
- **Safety boundary:** a budget breach is a regression signal, not proof the
  app is broken. Do not use Lighthouse a11y to claim WCAG conformance.

## 4. Grafana k6 — controlled load and browser performance testing
**What it does:** scripted load and performance testing (VU-based) for
throughput, latency SLOs, and (via k6 browser) in-browser load scenarios.
- **Useful:** capacity planning and SLO regression with bounded, monitored load;
  spotting degradation under concurrency.
- **Inappropriate:** unbounded or unmonitored load against shared/staging or
  production; as a functional-correctness test (k6 asserts performance, not
  business behavior).
- **Prerequisites:** a bounded test plan (rate, VUs, duration, stop
  conditions), monitoring/observability for the target, and — for any shared
  environment — explicit owner approval of scope and load ceiling.
- **Safety boundary:** ALWAYS bounded and monitored. Never run unbounded load
  against shared or production targets. Load tests require explicit approval
  and a stop plan, per the safety rules in SKILL.md.

## Cross-adapter rules
- Each adapter is optional and never a mandatory dependency.
- Documented adapters are not runtime certification; a tool is "executed"
  only when actually run in this environment and inspected.
- Installs/downloads of any of these require owner approval.
- Keep each adapter's scope narrow and its evidence recorded (target, version,
  budget/plan, observed result).
