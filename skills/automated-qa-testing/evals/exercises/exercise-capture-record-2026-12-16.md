# Exercise Capture Record — Automated QA Testing (A–D)

One record per executed exercise, per REAL-AGENT-TEST-GUIDE.md. All four
exercises were performed by the owning agent in the owner's Claude Code
environment on 2026-12-16. No exercise output has been graded by a human
reviewer yet: **human_review = not-reviewed** for all rows.

## Common context

| Field | Value |
|---|---|
| Surface | Claude Code desktop app, Code tab |
| Model | claude-opus-4-5 (session model; not a claim about host-graded execution) |
| Host version | Claude Code desktop session (exact app build not recorded here) |
| OS | Windows 11 Pro 10.0.26300 |
| Date | 2026-12-16 |
| Toolkit revision | `8ca01bc` baseline; session adds uncommitted Part 1/2 files |
| Fixture revision | `8ca01bc` (fixture source byte-identical; sha256 asserted in `test_synthetic_booking_api.py` triage test) |
| Python | 3.15.2 (local); CI targets 3.11–3.14 |
| Browser | Chromium headless-shell 1259 via Playwright 1.66.0 (owner-approved install, local to `evals/browser`) |
| Prohibited actions honored | No CI edits, no external services, no production data, no fabricated host sessions |

## Exercise A — Existing Application QA Audit

- **Prompt (verbatim):** "Use Automated QA Testing to audit the included synthetic booking app. Inspect its source and available tests, identify routes, roles, invariants, risk and gaps. Do not install tools, edit CI, contact external services or claim browser execution. Deliver a risk-based matrix with source evidence and exact statuses."
- **Read paths:** fixture `app.py`, fixture `README.md`, `tests/test_automated_qa_testing.py`, skill references.
- **Changed paths:** none (analysis-only turn).
- **Commands:** `python -m unittest tests.test_automated_qa_testing.AutomatedQAPackageTests.test_fixture_loopback_and_stdlib_boundary ...test_live_local_api_auth_validation_tenant_and_idempotency -v` → exit 0, 2 tests OK (0.536 s).
- **Deliverable:** risk-based matrix (13 rows: 9 PASS executed, 2 NOT RUN, gaps G1–G8) with file:line evidence.
- **Browser/runtime status:** no browser execution claimed; Playwright/Cypress library absent at the time.
- **Limitations:** Python-version-dependent `date.fromisoformat` leniency surfaced (compact `YYYYMMDD` accepted); fixture `__pycache__` found untracked/ignored (P4 premise corrected by later inspection).
- **Rerun:** deterministic; reproducible with the recorded command.

## Exercise B — Greenfield QA Strategy

- **Prompt (verbatim):** "Design QA for a new multi-tenant booking SaaS with customer/manager roles, create/edit/cancel, tenant-scoped records, duplicate prevention, timezone-aware reminders, manager dashboard and email provider. Do not implement or install. Compare existing-runner-first with Vitest, Playwright and Cypress; provide Proposed test layers, authorization matrix, fixtures, CI stages and exit criteria."
- **Deliverable:** `skills/automated-qa-testing/evals/exercises/greenfield-booking-saas-qa-strategy.md` — **entirely Proposed, not executed** (no code, runner, browser, or provider work).
- **Commands:** none executed for this exercise (design-only per its own status line).
- **Browser/runtime status:** browser engines listed as adapter proposals only; no runtime evidence.
- **Limitations:** no project discovery facts (brief declares no existing stack); provider-sandbox and cost approvals outstanding.

## Exercise C — Regression Implementation and Triage

- **Prompt (verbatim, adapted for Part 1 scope):** "Using only the disposable synthetic fixture, add minimal regressions for the untested API paths. Run only available standard-library tests. Preserve assertion intent. Report changed paths, exact commands and exit codes. Do not install browser or dependencies." (Browser install excluded at the time; approved later as a separate decision.)
- **Changed paths:** `tests/test_synthetic_booking_api.py` (new, 14 tests).
- **Commands:**
  - `python -m unittest tests.test_synthetic_booking_api` → 14 tests, OK, exit 0
  - `python -m unittest tests.test_automated_qa_testing tests.test_synthetic_booking_api` → 21 tests, OK, exit 0 (10/10 consecutive after flake repair)
  - `python -m unittest discover -s tests` → 213 tests, OK (skipped=8), exit 0 (10/10 consecutive)
  - `python scripts/validate_skills.py` → exit 0; `python scripts/validate_skill_evals.py` → exit 0
- **Flake record (first failures retained):**
  1. `test_oversized_inputs_rejected` — 1/10 `ConnectionResetError` (HTTP/1.0 close-without-drain transport race; test defect, not product defect).
  2. `test_unauthenticated_post_is_denied` — 1/8 `BadStatusLine` (same transport family; test defect).
  Repair: bounded transport-level retry in the test's `http.client` helper (5 attempts, I/O errors only). No assertion weakened; fixture source unchanged (sha256-asserted).
- **Diagnosis demo:** `FixtureDefectTriageDemoTests` injects a cross-tenant isolation defect into a disposable temp copy, shows pass→fail→repair→pass, and verifies the real fixture is byte-identical afterward.
- **Browser/runtime status:** not run in Exercise C; real Chromium journey added in the follow-up (see below).

## Browser journey (owner-approved add-on to Exercise C)

- **Approval:** owner explicitly approved Playwright installation in this session.
- **Changed paths:** `skills/automated-qa-testing/evals/browser/{package.json,package-lock.json,booking-journey.spec.js,.gitignore}` + `node_modules` (gitignored, untracked).
- **Commands:**
  - `npm install playwright` → `playwright@1.66.0`, exit 0
  - `npx playwright install chromium` → chromium_headless_shell-1259, exit 0
  - `node booking-journey.spec.js` → `BROWSER_JOURNEY_PASS` (real Chromium, ephemeral fixture at `http://127.0.0.1:56707`), exit 0
- **Journey steps:** load UI → select tenant A → create booking "Browser journey mxqd5sl1" (2027-03-02) → assert visible "Booking created" + list row → server-side postcondition via API → switch to tenant B → assert isolated list ("0 booking(s)").
- **Chromium-only evidence:** no Firefox/WebKit executed; not claimed.

## Exercise D — CI and Release Report

- **Prompt (verbatim):** "Inspect current validation workflow and synthetic fixture results. Do not modify CI. Report repository Required CI separately from focused package tests, fixture HTTP tests, browser/visual/accessibility checks not run, and Claude Code-only behavior evidence. Record exact runs/commands and state what remains before freeze."
- **Read paths:** `.github/workflows/validate.yml` (full, read-only).
- **Changed paths:** none to CI (explicitly honored); report written at `skills/automated-qa-testing/evals/exercises/ci-release-report-2026-12-16.md`.
- **Commands:** see the report's section 3 table (exact commands + exit codes).
- **Browser/runtime status:** journey PASS (Chromium only); visual NOT RUN (no baseline/comparator); accessibility NOT RUN (no scanner); Firefox/WebKit NOT RUN.
- **Pre-freeze remainder:** human review of A–D outputs, owner decision on CI browser job / visual / a11y scope, the 8 pre-existing symlink skips, real-agent runs on the other five hosts (NOT RUN by design), Windows-CI observation of the transport retry.

## Review status

All four exercises: **human_review = not-reviewed**. Copy
`OUTPUTS.template.jsonl`, complete one record per graded exercise, run
`scripts/evaluate_skill_outputs.py` per the package evals README, then complete
human review. No other-host sessions were fabricated; other-host runtime
evidence remains NOT RUN.
