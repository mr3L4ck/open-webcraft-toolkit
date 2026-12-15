# Deterministic Data, Isolation, and Failure Triage

## Test data lifecycle
Each test owns its state or uses a proven isolation boundary. Prefer per-test database schema/transaction/namespace, synthetic identities, unique IDs, temporary files/directories, explicit fixtures, idempotent setup, guaranteed teardown, and read-only shared references only with owner approval. Avoid shared mutable users, order dependencies and broad deletion filters. If cleanup fails, report the generated leftover; do not widen cleanup scope.

## Clock, randomness, concurrency
Use injected clocks or supported fake timers. Record random seed when property-based tests find a failure. Fix timezone and instant for DST boundaries. For concurrency, state the invariant first, for example one booking per idempotency key. Parallelize only against isolated state. Shared load tests require approved rate, concurrency, duration, monitoring and stop plan.

## External dependencies and AI
Stub email/SMS, payments, identity, storage, maps, search, analytics, webhooks and AI providers for deterministic routine tests. A mock verifies how the app handles that mock contract; it does not prove the real provider works. Use paid/provider sandboxes only with explicit approval and test credentials.

For AI-backed behavior, separate fixed provider-response application tests from stochastic model-quality evaluation. Keep a reviewed offline evaluation set. Live model calls require approval because they can disclose data, incur cost and vary across runs.

## Failure taxonomy
| Class | Diagnostic question | Handling |
|---|---|---|
| Product defect | Does app behavior violate a requirement/invariant? | Preserve evidence, fix, add regression |
| Test defect | Is assertion, selector or setup wrong/coupled? | Correct test without lowering intent |
| Fixture/data defect | Is setup shared, stale or invalid? | Repair isolation and cleanup |
| Environment/tool failure | Is runner/browser/service unavailable? | BLOCKED; restore only with approval |
| Flaky behavior | Do relevant runs disagree? | Record all outcomes, investigate nondeterminism |
| Unknown | Is evidence insufficient? | Keep open; do not guess |

## Retry, quarantine and reproducibility
Retry is evidence, not a pass eraser. Record the first failure and every retry. Quarantine only with owner-approved reason, tracking reference, owner, date/expiry, visible CI status and replacement plan. Skipped/quarantined checks are not PASS.

Capture exact command, revision, runtime, browser, random seed, locale/timezone, config, artifacts and cleanup. Re-run the narrow failing case before the suite. Change one variable at a time. Keep pre-existing failures distinct from newly introduced ones.
