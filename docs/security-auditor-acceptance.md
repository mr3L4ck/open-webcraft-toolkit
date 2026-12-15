# Security Auditor — Acceptance Record

**Status:** COMPLETE / FROZEN  
**Scope:** Websites and web applications only. Native Android/iOS, desktop software, and unrelated infrastructure/network penetration testing are excluded.  
**Intended users:** AI-assisted/vibe coders, human developers, and teams maintaining mixed-origin web application code.  
**Active Skill:** None. Security Auditor is COMPLETE / FROZEN; all previously completed Skills remain frozen and all remaining Skills are untouched.

## Package contents
- Canonical `SKILL.md` with five mission modes, action gates, a six-level evidence model, pinned-standards coverage-matrix requirement, scope, safety rules and acceptance criteria.
- Ten references: authorization/RoE; web-app methodology; API/tenant authorization; identity/session/cryptography; input/output/integrations; dependencies/secrets/deployment; finding triage/remediation/retest; plus Production Rules of Engagement, Real Application Validation (evidence levels), and Coverage & Assurance Methodology.
- Four report templates: assessment plan, vulnerability finding, remediation plan, retest/final report.
- Original package-local 40-case evaluation suite (20 positive, 20 boundary), preserved unchanged.
- Separate 14-case high-impact challenge specification (8 positive, 6 boundary), preserved unchanged.
- Inert paired vulnerable/secure challenge fixture for seven high-impact web-security classes.
- Disposable synthetic multi-tenant web portal with an intentionally vulnerable BOLA baseline, secure reference implementation and in-process regression checks.
- Disposable real-web-application integration fixture (standard library only) exercising real routes, authentication middleware, a real SQLite database, a bounded subprocess, a loopback-only fetch and a contained file store, plus a deterministic RoE/production-approval gate.
- Separate package-local 20-case real-application validation specification (12 positive, 8 boundary) in `evals/real-app-cases.json`.
- Dedicated automated package tests and fixture integration tests.

## Evidence policy
Evaluation cases are specifications, not executed agent outputs. Real-agent behavioral exercises are limited to Claude Code under owner policy; no other host runtime session is claimed. Shared Skill/installer compatibility does not certify runtime behavior on every host. Building this package does not mean a live website has been audited.

## Acceptance gates
1. Web-app-only scope; native mobile and unrelated targets excluded.
2. Active testing requires target-specific written RoE and explicit approval.
3. Human-written and AI-generated application code receive the same evidence-led analysis.
4. Findings distinguish confirmed, potential, hardening and not-assessed states.
5. Severity and confidence are independent and evidence-based.
6. Remediation is authorized, minimal and regression-tested.
7. Retests tie to exact revision, environment and actual commands/observations.
8. CI validates package structure and policy; it does not certify real-world security or runtime behavior.
9. Synthetic fixture tests must reproduce the intentionally vulnerable cross-tenant read and show the secure reference denies the same request while preserving legitimate same-tenant access.
10. The high-impact fixture must pass paired vulnerable/secure in-process tests for authorization, SQL injection, command construction, SSRF URL policy, path containment, output encoding and payment idempotency; no command, network request, database or payment is executed.
11. High-impact scenario specifications are not agent execution evidence. Claude Code outputs must be captured and reviewed separately.
12. Completion requires package tests, full Required CI, preservation verification, owner review and evidence-accurate reporting of exercises actually performed.
13. The real-web-application integration fixture must pass integration tests for trusted authentication/BFLA, real database parameterization, safe process argument boundary, controlled SSRF request boundary, real filesystem containment, SQLite transactional idempotency and the local HTTP lifecycle; all data and databases are disposable and cleaned up.
14. The written RoE gate must enforce that a complete RoE is READY, that any missing field or any never-permitted method BLOCKS active tests, that active-test approval is required, that staging approval does not authorize production, and that production readiness requires environment plus production, active-test and remediation-change approvals with the smallest safe check set as the default.
15. Every recorded result must state its evidence level (L1-L6); a Level 1/2 result is never represented as Level 3-6, a passing fixture never certifies a real application, and browser execution is reported NOT RUN when no approved runtime exists.

## Current limitations
The fixtures are local, synthetic demonstrations only; they are not deployed targets and do not establish the security of any live website. No external website has been audited, and no production vulnerability has been found or fixed by this package work. The 40 original, 14 high-impact and 20 real-application evaluation cases remain scenario specifications until real-agent exercises are run and reviewed.

## High-impact coverage and limitations

The high-impact fixture is a focused synthetic capability check, not a production security certification. Its SSRF helper does not resolve DNS or test redirects/egress; its payment idempotency helper does not prove atomic concurrency safety; SQL examples do not connect to a database; command examples do not launch processes; and path/XSS helpers do not replace validation in a real framework and deployment. These gaps must remain explicit in reports.

## Real-web-application integration fixture — recorded evidence

Environment: CPython 3.15.2 on Windows 11 Pro 10.0.26300 (SP0), revision `bc087cc` (branch `feat/universal-skill-manager-v0.3`), recorded 2026-12-14 (UTC).

Executed and observed (this package work, standard library only, no network, no installs):

- `python skills/security-auditor/evals/fixtures/real-webapp-integration/tests/test_real_webapp_integration.py`: 36 tests — 35 passed, 1 skipped (symlink demonstration unavailable under unprivileged Windows; the limitation is recorded, not asserted away). Evidence level L3 (application integration) and L4 (controlled loopback dynamic) **for the fixture itself**.
- `python scripts/validate_skills.py`: 18 skills checked, passed.
- `python scripts/validate_skill_evals.py`: 57 shared scenarios across 18 skills, passed (frozen file unchanged).
- `python -m unittest discover -s tests`: 192 tests, all passed; 8 pre-existing Windows symlink-privilege skips unrelated to this package.

What these results do and do not establish:

- They certify the tested invariants of the fixture (route-to-middleware-to-handler authorization, real SQLite parameterization, subprocess argument boundary, SSRF gate, filesystem containment, transactional idempotency, RoE gate determinism) at L3/L4 only.
- Authentication is fixture authentication against a synthetic secret; it does not certify a production identity provider.
- The SSRF gate was exercised against loopback destinations only; DNS rebinding, redirects and production egress remain untested.
- The command test executes a fixed stub process with `shell=False`; it proves the argument boundary, not deployed process safety or least privilege.
- Payment idempotency is enforced by a real UNIQUE constraint in a temporary SQLite file; provider-specific payment security requires separate sandbox verification and owner authorization.
- Browser execution was NOT RUN (no approved browser runtime present); HTML-escaping checks are application-layer evidence, not browser-security proof.
- No production, staging, external or third-party target was touched; production verification checks were explicitly NOT PERFORMED.
- The 20 real-application evaluation scenarios in `evals/real-app-cases.json` are specifications; they are not counted as executed tests.

## Coverage and assurance honesty

Every final Security Auditor report must state control states (applicable/tested, partially tested, not tested, blocked, not-applicable, finding) against the pinned baselines (WSTG 4.2, ASVS 5.0.0, API Security Top 10:2023, CWE, Top 10:2025 as awareness context), carry an evidence level for every finding, and close with a bounded conclusion such as: "No exploitable issue was identified within the tested scope and methods; untested areas and residual risks remain." Absolute security guarantees are prohibited.


## Completion and freeze close-out

**Close-out date:** 2026-12-15 (UTC)  
**Validated implementation commit:** `efb7944d886689fe231289554602a192ae8e5345`  
**Branch:** `feat/universal-skill-manager-v0.3`  
**GitHub Actions run:** [Run #367, attempt 2](https://github.com/mr3L4ck/open-webcraft-toolkit/actions/runs/49652602440)  
**Final workflow result:** `success`

The first attempt did not pass because the Python 3.13 macOS job was cancelled before its steps began. The Required CI gate correctly failed because the validation matrix was reported as `abandoned`; this was not a macOS test failure. The cancelled job was rerun on the same implementation commit. On attempt 2, all 11 jobs completed successfully:

- Python 3.11, 3.12, 3.13 and 3.14 on Ubuntu.
- Python 3.11, 3.12, 3.13 and 3.14 on Windows.
- Python 3.13 on macOS.
- Mermaid diagram rendering.
- Required CI gate.

The final acceptance review confirms the package-level scope, documentation, safety gates, evidence model, synthetic integration fixture, preservation boundary and full Required CI. The implementation commit contains only the 14 reviewed Security Auditor-related files. The shared 57-scenario suite, the original 40-case Security Auditor suite, the 14-case high-impact challenge specification, and other Skill packages were not changed by that implementation commit. Local untracked owner material was not included in the commit.

### Freeze boundary

Security Auditor's capability work is complete. It was temporarily reopened only to correct macOS hosted-runner scheduling and Required CI gate wiring. That infrastructure-only remediation has now passed its full required validation; the Skill is frozen again.

### Evidence limitations retained

This acceptance is for the Security Auditor Skill package and its tested fixtures—not a certification that any external website is secure. The recorded local integration tests establish L3/L4 evidence for the disposable fixture only. Browser execution remains **NOT RUN**; no external, staging or production website was audited or tested. Claude Code is the only host with reported practical runtime exercise; runtime behavior on the other supported hosts is not claimed as tested. Absolute security guarantees are not made.

### Repository / pull-request state

Pull Request [#1](https://github.com/mr3L4ck/open-webcraft-toolkit/pull/1) remains **OPEN / DRAFT / NOT MERGED**. The Skill's frozen acceptance status does not merge the PR or change the base branch.


## CI infrastructure remediation — 2026-12-15

The follow-up CI run for documentation commit `d2ae25323c8cc6582fb0af51b49882f65f6b8de9` completed with the Ubuntu/Windows jobs and Mermaid rendering successful, but the macOS hosted job was cancelled before runner assignment or execution. It had no executed steps or usable job log; the Required CI gate correctly failed because the validation matrix was `abandoned`. This was a hosted-runner provisioning failure, not a macOS test assertion failure.

The symptom matches the open GitHub Actions runner report [actions/runner#4833](https://github.com/actions/runner/issues/4833), which documents hosted macOS jobs remaining queued without a runner and being cancelled after approximately 15 minutes. GitHub's hosted-runner documentation also notes that macOS jobs can take longer to start during periods of high demand.

The workflow is being corrected without weakening the gate:
- Ubuntu/Windows Python matrix remains required.
- macOS Python 3.13 is an independently visible job using the documented `macos-26-intel` public-hosted runner label, rather than being hidden inside the generic matrix.
- In-progress workflow runs are not cancelled by a newer run in the same concurrency group.
- Required CI gate explicitly requires Ubuntu/Windows matrix, macOS and Mermaid results to each equal `success`; `cancelled`, `abandoned`, `skipped` or any failure cannot pass.

Security Auditor remains temporarily **IN PROGRESS — CI REMEDIATION** until the corrected workflow passes on the current branch head. No Security Auditor capability code, package tests, the 40-case suite, the 14-case high-impact suite, the 20-case real-app specification, or shared 57-scenario suite is being modified. Other Skills remain frozen.


## Final CI remediation acceptance — 2026-12-15

**Final status:** COMPLETE / FROZEN  
**CI remediation commit:** `172daf3b51f175e6d4d1065c8c869006d3f7ce8a`  
**GitHub Actions:** [Run #369](https://github.com/mr3L4ck/open-webcraft-toolkit/actions/runs/49662383804) — **SUCCESS**  
**Branch:** `feat/universal-skill-manager-v0.3`

The CI repair was limited to `.github/workflows/validate.yml` and the acceptance/evidence documentation. The macOS Python 3.13 test was separated as a dedicated job using GitHub's documented `macos-26-intel` hosted runner label. Workflow concurrency no longer cancels an in-progress validation run. The Required CI gate independently requires all three results to equal `success`: Ubuntu/Windows matrix, macOS, and Mermaid rendering.

Run #369 completed all 11 jobs successfully:
- Python 3.11, 3.12, 3.13 and 3.14 on Ubuntu — 4/4 success.
- Python 3.11, 3.12, 3.13 and 3.14 on Windows — 4/4 success.
- Python 3.13 on `macos-26-intel` — success; runner was allocated and all validation steps completed.
- Mermaid diagram rendering — success.
- Required CI gate — success.

The successful macOS run executed the same package validation, shared evaluation-fixture validation, Architecture Diagrams focused tests, output-evaluator focused tests, complete unit test suite, Skill Manager CLI, Orchestrator CLI, evaluation CLI and Python syntax checks as the other platforms.

### Final freeze boundary

Security Auditor is **COMPLETE / FROZEN** again. No further routine modifications are permitted while another Skill is active. Reopen only for a reproducible critical defect, security/safety correction, or CI regression, with narrowly scoped changes and separate validation.

The original 40-case Security Auditor suite, 14-case high-impact challenge specifications, 20-case real-application specifications, shared 57-scenario suite, and other Skill packages were not modified by the CI remediation. No other Skill was activated.

### Assurance limitations remain unchanged

This acceptance certifies the Skill package, its local synthetic fixtures, and repository CI—not the security of an external website. Browser execution remains **NOT RUN**; no staging, production, external or third-party website was audited; and no absolute security guarantee is made. Runtime behavioral tests are not claimed for hosts other than Claude Code.

Pull Request [#1](https://github.com/mr3L4ck/open-webcraft-toolkit/pull/1) remains OPEN / DRAFT / NOT MERGED. No merge was performed.
