# Real Application Validation Methodology

## Evidence levels

Every result must state its actual evidence level. A lower level never
represents a higher one, and a passing synthetic fixture never certifies a
real application.

| Level | Name | What it is | What it may claim |
|---|---|---|---|
| L1 | Static/source/configuration review | Code, config and manifest inspection. | Missing enforcement on a fully visible path; not runtime behavior. |
| L2 | Unit/helper tests | Focused in-process assertions, synthetic helpers. | The tested in-process invariant only. |
| L3 | Application integration tests | Real routes, middleware, services and adapters exercised in-process (WSGI call, repository, argument boundary). | The exercised path on the tested revision in the stated environment. |
| L4 | Controlled local end-to-end/dynamic | Real HTTP request/response on loopback/ephemeral port, disposable data, deterministic cleanup. | The exercised endpoint behavior under controlled local conditions. |
| L5 | Authorized staging verification | Active tests on the owner's staging target under complete RoE. | The tested controls on that staging target and revision. |
| L6 | Authorized production verification | Explicitly authorized, scoped, non-destructive production checks under complete RoE plus production approval. | The recorded check set on the recorded revision; nothing broader. |

Rules:

- A finding or assurance statement must carry its level; "verified" without
  a level is forbidden.
- L1/L2 results must never be written as L3–L6.
- L5 does not certify production; L6 does not certify other revisions,
  tenants, environments or untested controls.
- Untested categories are reported as untested with residual risk, never as
  secure.

## Fixture-to-target transfer rule

Results obtained on a package fixture (such as
`evals/fixtures/real-webapp-integration`) establish the fixture's own
invariants at L3/L4 only. Transferring a fixture result to a target
application requires re-executing the corresponding check on the target's
actual code paths at the target's achievable level, with the target's
revision recorded. The fixture is a template and a capability demonstration,
not a substitute.

## Real-boundary validation expectations

For each real boundary, record both what was exercised and what remains
untested:

- **Database/SQL:** real disposable database (e.g. SQLite) through the
  application's actual query sink; parameterization verified with SQL-like
  input and a legitimate lookup. Untested: production database engine
  behavior, ORM/driver versions, stored procedures and migration state.
- **OS command:** fixed test executable and disposable stub process;
  `shell=False`; malicious input confirmed inert as a single argument;
  exact executable and argv recorded. Untested: deployed process model,
  least privilege, resource limits and real binary behavior.
- **SSRF/network:** controlled loopback-only server or isolated synthetic
  transport; URL validation exercised to the request boundary; unapproved
  local destinations rejected before the sink. Untested: DNS rebinding,
  redirects, production egress and proxy behavior.
- **Filesystem:** real temp root; in-root access allowed, out-of-root denied;
  symlink/TOCTOU limitations recorded. Untested: deployed filesystem,
  permissions model and mount boundaries.
- **Browser/XSS:** the application's actual HTML/template output verified for
  inert rendering of untrusted content. A real browser E2E test counts
  toward L4 only when an approved browser/runtime already exists and is
  actually executed; otherwise browser execution is NOT RUN, never PASS.
  String escaping alone is not browser-security proof.
- **Payment/business logic:** real disposable database, UNIQUE
  idempotency constraint, transactional first-write-wins; concurrent
  duplicates settle exactly once. A local fake adapter is synthetic:
  provider-specific payment security requires separate sandbox verification
  and owner authorization.
- **HTTP lifecycle:** loopback bind on an ephemeral port with deterministic
  startup/cleanup; no external request ever leaves the controlled boundary.

## Recording an executed run

Record for every executed check: exact prompt/command, host/OS/interpreter
and versions, repository revision, environment, expected vs actual,
evidence level, residual risks and cleanup result. A run that was planned but
not executed is reported as NOT RUN. Specifications are never counted as
executed tests.

## Browser capability detection

Discover, do not install: if the target project already ships a browser
test harness (Playwright, Cypress or equivalent) with pinned, locked and
installed dependencies, it may be run within the RoE after owner approval.
Otherwise report the capability as unavailable and continue with the
non-browser validation described above. Never install a browser, scanner,
package or global tool without approval.

## Tool discovery

Record, per capability: available (repo-native tool + version), unavailable
(no tool present), or blocked (tool present but not approved). Supported
when present and approved: SAST/source analysis, dependency/SCA and
lockfile review, local secret scanning without external upload,
configuration/IaC scanning, DAST against exact authorized targets, browser
testing via the project's existing harness, API/integration tests and
framework-native database/application test harnesses. Scanner output is an
evidence lead, never automatically a finding.
