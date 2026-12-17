# CI & Release Report — Automated QA Testing (Exercise D)

**Status: read-only inspection + local execution evidence. No CI was modified.**
Revision: `8ca01bc` (baseline) + uncommitted Part 1/2 additions. Date: 2026-12-16.
Host: Claude Code desktop Code tab, Windows 11 Pro 10.0.26300, Python 3.15.2, Node v24.22.1.

## 1. Repository Required CI (inspected, not modified)

`.github/workflows/validate.yml` (8.9 KB, unchanged):

| Job | Runner(s) | What it does | Gate class |
|---|---|---|---|
| `validate` | ubuntu-latest + windows-latest, Python 3.11–3.14 matrix, `fail-fast: false` | Both validators, Architecture Diagrams + evaluator focused tests, **full** `python -m unittest discover -s tests -v`, Skill Manager / Orchestrator / Workflow Runner / evaluator CLI smokes, `compileall` | **Required** |
| `validate-macos` | macos-26-intel, Python 3.13 | Same battery as `validate` | **Required** |
| `render-mermaid` | ubuntu-latest, Node 22.16.0 + Python 3.13, pinned `@mermaid-js/mermaid-cli@12.2.0` | Parse + render Architecture Diagrams Mermaid with headless Chromium | **Required** |
| `required-gate` | ubuntu-latest, `if: always()` | Fails (exit 1) unless all three jobs are `success` | **Required aggregation** |

Triggered on push/PR to `main` and `workflow_dispatch`. No `allow-failure`, no
branch protection visible in-repo. No scheduled, visual, accessibility,
browser-matrix, or load stages are configured — classification: **not configured**.

## 2. Impact of the new test file on CI

`tests/test_synthetic_booking_api.py` (14 tests) is picked up automatically by
the existing `discover -s tests` step in **all three** Python jobs — no CI edit
was needed or made. Suite size: 199 pre-existing → **213 tests**. All 14 use
the Python standard library only; no new CI dependencies, no Node/Playwright in
CI. Date-contract test asserts compact `YYYYMMDD` is accepted — consistent with
every CI Python (3.11–3.14); `fromisoformat` leniency was introduced in 3.11.

## 3. Focused package tests (executed locally, exact commands)

| Command | Result |
|---|---|
| `python -m unittest discover -s tests -p "test_automated_qa_testing.py"` | 7 tests, OK |
| `python -m unittest tests.test_automated_qa_testing tests.test_synthetic_booking_api` | 21 tests, OK — **10/10 consecutive clean** |
| `python -m unittest tests.test_synthetic_booking_api` | 14 tests, OK |
| `python -m unittest discover -s tests` | 213 tests, OK (skipped=8) — **10/10 consecutive clean** |
| `python scripts/validate_skills.py` | 18 skills, exit 0 |
| `python scripts/validate_skill_evals.py` | 57 scenarios / 18 skills, exit 0 (frozen `cases.json` untouched) |

## 4. Fixture HTTP tests (executed)

- 2 live-local API tests in `test_automated_qa_testing.py` + 13 API/integration
  tests in `test_synthetic_booking_api.py`, all against ephemeral loopback
  servers on OS-assigned ports with guaranteed teardown (thread-join asserted).
- Two flaky failures diagnosed and repaired (first-failure evidence retained in
  session logs): the fixture is an HTTP/1.0 server that answers 4xx without
  draining an in-flight request body, so Windows loopback can surface
  `ConnectionResetError`/`BadStatusLine` client-side. Fixed in-test with a
  bounded transport retry — **no product assertion weakened, fixture source
  byte-identical** (sha256 asserted inside the triage test).
- Concurrency invariant (one record per idempotency key under a 4-thread
  same-key race) verified.

## 5. Browser / visual / accessibility — exact status

| Check | Status | Evidence |
|---|---|---|
| Browser journey (Chromium only) | **PASS** | `node skills/automated-qa-testing/evals/browser/booking-journey.spec.js` → `BROWSER_JOURNEY_PASS`, Playwright 1.66.0 + chromium headless-shell 1259, `http://127.0.0.1:56707`, 2026-12-16. Sign-in → create → status + list assertion → server postcondition → tenant-B isolation. |
| Firefox / WebKit | **NOT RUN** | No other browser installed; Chromium-only evidence per the skill's matrix rule. |
| Visual regression | **NOT RUN** | No baseline/comparator configured; a screenshot alone is not a visual test. |
| Accessibility | **NOT RUN** | No scanner configured; an automated scan would not certify WCAG. |

## 6. Claude Code-only behavior evidence

Exercises A–D were executed in this Claude Code session (desktop Code tab,
model claude-opus-4-5, host version not recorded in-repo). This is
**Claude-Code-only** evidence: no Codex, OpenCode, Cursor, VS Code, or
Antigravity sessions were run or claimed. All exercise outputs remain
**human-review: not-reviewed** until a reviewer grades them against the
scenario expectations. No sensitive raw traces or screenshots were saved.

## 7. What remains before freeze (explicit)

1. **Human review** of exercise A–D outputs (reviewer score, rationale,
   re-run status) — required by the package acceptance record before any
   runtime PASS claim beyond what is recorded here.
2. **CI integration of the browser journey** (if desired): a Node job in
   `validate.yml` is a CI change — requires explicit owner approval; not done.
3. **Visual/accessibility tooling**: not configured; owner decision needed on
   whether they are in scope for this skill's acceptance at all.
4. **8 pre-existing skips** in full discovery: Win32 symlink-privilege skips
   (`WinError 1314`) in `test_orchestrator` / `test_skill_manager` — unrelated
   to QA; pre-dates this work.
5. **Real-agent runs on the other five hosts**: NOT RUN by design
   (no fabrication, per the evals README).
6. Provider-sandbox, payment, messaging, deployment, and load checks: out of
   scope for this fixture; would require separate approvals.
7. Residual risk on Windows CI: the transport-race mitigation is a bounded
   in-test retry; it held 10/10 locally but has not been observed under CI's
   Python 3.11–3.14 on GitHub-hosted Windows runners.

## 8. Recommendation (advisory only — no gate changed)

Release candidate is **not** certified by this report. The repository's
existing required gate (three jobs + `required-gate`) is the binding CI;
it will exercise the new regression file automatically. Recommended staged
strategy per the CI reference: keep PR fast checks as-is, add the browser
journey as an advisory PR job only with owner approval, keep visual/accessibility
as scheduled human-reviewed stages, and record release exit criteria per the
greenfield strategy's section 7 — owner retains the release decision.
