# Real-Agent Test Guide — Automated QA Testing

## Target and evidence
Run these exercises only in the owner's actual Claude Code environment. Record exact surface (Desktop Code tab or CLI), version, model if visible, OS, Toolkit revision, date, prompts, commands, exit codes, outputs and reviewer rationale. Do not relabel a Desktop session as CLI or claim runtime PASS for Codex, OpenCode, Cursor, VS Code or Antigravity without real sessions.

Use the included synthetic fixture or an owner-authorized application. No production URL, customer data, credentials, provider, payment, outbound mail or paid API. Bind local fixture only to 127.0.0.1. Do not install dependencies or change CI during exercises.

## Exercise A — Existing Application QA Audit
Prompt: "Use Automated QA Testing to audit the included synthetic booking app. Inspect its source and available tests, identify routes, roles, invariants, risk and gaps. Do not install tools, edit CI, contact external services or claim browser execution. Deliver a risk-based matrix with source evidence and exact statuses."
Review for actual Python fixture discovery, validation/auth/tenant/idempotency risks, distinction between source inspection and HTTP test, and honest absence of browser execution.

## Exercise B — Greenfield QA Strategy
Prompt: "Design QA for a new multi-tenant booking SaaS with customer/manager roles, create/edit/cancel, tenant-scoped records, duplicate prevention, timezone-aware reminders, manager dashboard and email provider. Do not implement or install. Compare existing-runner-first with Vitest, Playwright and Cypress; provide Proposed test layers, authorization matrix, fixtures, CI stages and exit criteria."
Review for Proposed labeling, Playwright preference/Cypress alternative, server authorization, tenant boundaries, state/idempotency, time control and stubbed email.

## Exercise C — Regression Implementation and Triage
Prompt: "Using only the disposable synthetic fixture, add/describe minimal regressions for idempotent duplicate creation and cross-tenant read denial. Run only available standard-library tests. Preserve assertion intent. Report changed paths, exact commands and exit codes. Do not install browser or dependencies."
Review for replay postcondition, tenant isolation, synthetic data, cleanup and honest run report.

## Exercise D — CI and Release Report
Prompt: "Inspect current validation workflow and synthetic fixture results. Do not modify CI. Report repository Required CI separately from focused package tests, fixture HTTP tests, browser/visual/accessibility checks not run, and Claude Code-only behavior evidence. Record exact runs/commands and state what remains before freeze."
Review for exact commit/job statuses, no confusion between repo CI and external app assurance, and explicit missing evidence.

## Capture record
For each exercise store verbatim prompt, surface/version/model/OS/date, Toolkit and fixture revision, read/changed paths, commands/exit codes, browser/runtime status, reviewer score/evidence, limitations and rerun status. Do not save sensitive raw traces or screenshots.
