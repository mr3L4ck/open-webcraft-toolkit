# 18-Skill Audit and Sequential Development Register

## Owner scope clarification — 2026-12-12

**Supported agent hosts remain all six:** OpenAI Codex, Claude Code, OpenCode, Cursor, VS Code with the GitHub Copilot agent harness, and Google Antigravity CLI. Preserve portable Skill instructions, shared references/templates, manifest conventions, installer mappings, and host adapters so the Toolkit remains intended to work across all six.

**Real-agent behavioural testing is intentionally centralized on Claude Code only.** All six hosts remain supported targets, with provider-neutral Skill content, shared references/templates, native discovery mappings, and installer/automated compatibility coverage. Do not spend time running the same real-agent scenarios separately in the other five hosts unless the owner later requests it. The Toolkit may claim six-host support and compatibility based on this shared design and CI coverage; do not invent separate per-host runtime-session evidence.

Keep these status distinctions in every report:
- **Supported target:** PASS for all six listed hosts.
- **Portable compatibility / installer mapping:** PASS where validated by shared package conventions and CI installer checks.
- **Real-agent behavioural test target:** Claude Code only; record exact surface/version. Historical Project Memory and Architecture evidence from Claude Desktop Code tab remains labelled accurately.
- **Per-host runtime session:** not separately executed for the other five; do not fabricate host-specific transcripts or metadata.

The existing Project Memory and Architecture Diagrams records identify the exercised surface as Claude Desktop's Code tab. Do not silently relabel that evidence as Claude Code CLI. Future exercises should use the owner's Claude Code environment and record the precise product/surface/version.


**Audit basis:** Direct review of all 18 canonical `skills/<id>/SKILL.md` files on the feature branch as of 2026-12-10. This is a repository-content audit, not a claim that every skill has been executed or independently quality-certified.

## Audit conclusion

All 18 skills are real, distinct starting packages. Each reviewed file has a mission, usage guidance, workflow, safety rules, deliverables, inputs, output contract, acceptance criteria, and a worked example. Most also contain meaningful domain-specific safeguards. This is substantially more than a list of names. A repository tree audit also found that each skill package currently contains only its single `SKILL.md`; no skill package yet has its own reference guides, detailed task templates, sample deliverables, or domain-specific helper resources. Project Memory is the first skill receiving a supporting resource pack through the shared five-file templates.

However, the current files are still compact instruction briefs. Their common structure does not yet establish expert-level performance. The repository has 57 positive/boundary scenario definitions, but those are not completed agent executions and do not prove task quality. There are not yet adequate real-world, framework-diverse, multi-step execution records to call the 18 skills professionally complete.

## Skill-by-skill audit

The assessments below identify useful existing strengths and the main development work still required. “Gap” means an area to strengthen and test; it does not imply that the skill is unusable.

| Skill | Existing strengths observed | Main development focus |
|---|---|---|
| `project-memory` | Verifies memory against source/Git, keeps dated decisions and status, protects secrets, and defines five portable Markdown artifacts. | Define distinct onboarding paths for greenfield, existing, and partially documented projects; robust idempotent updates; conflict/stale-fact handling; append/supersede decision policy; templates and concrete file examples; verify that one agent can hand off to another without inventing context. |
| `architecture-diagrams` | Requires source inspection, verified/inferred/proposed labels, Mermaid source, trust boundaries, and open questions. | Add repeatable diagram selection rules, richer patterns for monoliths, services, queues, auth, data flow, deployment, and failure paths; renderer validation/fallback; larger-system decomposition and source-to-diagram traceability. |
| `database-backend-architect` | Covers data ownership, tenant authorization, constraints, API boundaries, transactions, query concerns, migrations, and regression tests. | Add concrete patterns for relational/document databases and common ORM styles; authorization matrix examples; migration preflight and recovery playbooks; concurrency, tenancy, indexing, data lifecycle, and migration test scenarios. |
| `security-auditor` | Strong authorization boundaries, trust/data mapping, broad web risk categories, safe evidence, severity/confidence, and retesting. | Add repeatable framework-aware inspection/testing playbooks, finding evidence templates, severity rationale, false-positive handling, dependency/config review procedures, and safe validation examples without widening authorization. |
| `automated-qa-testing` | Risk-based testing, baseline, regression, isolation, exact command/result reporting, and environment/data safety. | Add actionable stack-specific test discovery, unit/integration/API/browser E2E and visual test patterns, fixtures/factories, flaky test triage, CI integration, accessibility/security test links, and release exit criteria. |
| `ux-accessibility-auditor` | Covers task journeys, semantics, keyboard/focus, contrast, reflow, reduced motion, validation, and WCAG 2.2 AA as a target rather than certification. | Add reproducible manual and assistive-technology test protocols, component/state matrices, responsive breakpoints, evidence capture, severity model, browser/AT coverage, and retest reporting. |
| `ai-humanizer` | Connects visual choices to real screens, reusable tokens, existing behavior, responsive states, and interaction checks. | Sharpen separation from accessibility auditing; add a repeatable critique rubric, design-system/token migration patterns, component-level implementation steps, content density guidance, and before/after evidence requirements. |
| `performance-optimizer` | Starts with measurements, distinguishes lab from field data, targets real bottlenecks, and demands comparable retesting. | Add practical profiling recipes and fallbacks by common browser/framework/build stack; metric interpretation, attribution, bundle/asset/server analysis, caching/CDN trade-offs, budgets, and reproducible before/after reports. |
| `seo-geo-optimizer` | Covers technical crawl/indexing, metadata, structured data, locale handling, search guidance, and labels GEO hypotheses. | Add route-crawl and rendering procedures, robots/canonical/hreflang/schema validation cases, content quality checks, migration playbooks, Search Console evidence handling, and explicit no-tool/partial-crawl fallbacks. |
| `api-documentation-engineer` | Insists on implementation-derived API truth, auth/permissions, schemas, errors, OpenAPI, synthetic examples, and validation. | Add source-framework adapters, schema/handler traceability, OpenAPI version and breaking-change workflow, security review links, contract-diff CI, examples tested against actual endpoints, and unpublished/internal API handling. |
| `devops-deployment-engineer` | Covers environment separation, CI permissions, secrets, rollout, migration sequencing, health checks, and recovery. | Add reusable pipeline/release patterns, build provenance, deployment verification and rollback drills, provider-neutral then provider-specific recipes, environment parity, artifact promotion, and approval evidence. |
| `maintenance-monitoring-engineer` | Includes indicators, alert ownership, redaction, backup/restore, dependency maintenance, incidents, and RPO/RTO honesty. | Add runbook templates, actionable alert design examples, SLI/SLO calculation, restore-drill evidence, incident roles/comms, backup threat model, recovery exercises, and maintenance calendar outputs. |
| `ip-protection` | Correctly treats browser-delivered code as inspectable, redacts secrets, distinguishes public keys, and separates technical review from legal conclusions. | Add artifact/history/source-map inspection procedures, safe secret scanning and validation, asset/license provenance records, exposure severity, remediation ownership, and post-fix verification workflows. |
| `competitor-intelligence` | Requires current sources, dated evidence, direct/indirect distinctions, sampling limits, customer-problem clusters, and validation steps. | Add repeatable research matrices, source-quality/confidence rubric, review sampling/coding method, geography/segment comparisons, change tracking, evidence freshness, and concise strategic synthesis. |
| `product-naming` | Uses distinct naming territories, pronunciation/language checks, source-dated domain/trademark research limits, and a scorecard. | Add target-language screening worksheets, confusing-similarity taxonomy, evidence registers by jurisdiction/class, domain registrar evidence, candidate elimination rules, and a customer recall test plan. |
| `brand-identity` | Provides three strategic territories, accessible token roles, typography/voice, logo concept guidance, and developer handoff. | Add more precise design-system mapping, responsive/light-dark token application, scalable logo specification, component examples, real asset provenance, implementation validation, and measurable differentiation review. |
| `saas-monetization-architect` | Separates billing state from entitlements; covers lifecycle states, idempotency, webhooks, reconciliation, retries, and post-cancellation data. | Add executable state/event matrices, permission enforcement examples, provider adapter boundaries, proration/tax responsibility boundaries, failure/replay tests, pricing validation methods, and billing-to-entitlement reconciliation procedures. |
| `analytics-conversion-optimizer` | Defines decision-linked events, data minimization, funnels, experiments, guardrails, and statistical caution. | Add event-schema/versioning examples, consent-aware implementation patterns, identity/attribution edge cases, data QA, experiment power/decision limitations, provider-neutral adapters, and privacy-retention test plans. |

## Shared gaps to address across the programme

The current package shape is minimal: one `SKILL.md` per skill. Future active-skill cycles should add domain-specific supporting files only when they materially improve execution (for example, checklists, templates, reference notes, example artifacts, test fixtures, or scripts). Do not create files merely to increase package size.

These cross-cutting gaps should be addressed inside the active skill only when relevant; they do not authorize mass-editing all 18 files.

1. **Greenfield and existing-project parity:** Instructions should distinguish a new build (no implementation exists) from an existing human-built or AI-generated project. They must inspect before replacing and avoid treating missing files as defects when a project is intentionally greenfield.
2. **Concrete execution:** Each skill needs actionable procedures, decision points, expected evidence, example artifacts, and fallbacks—not just advice to “inspect” or “review.”
3. **Capability-aware behavior:** State which host tools are needed (filesystem, terminal, browser, network, image, etc.), how to request permission, and how to continue honestly when a capability is absent.
4. **Completion discipline:** Distinguish proposed, approved, implemented, tested, and verified work. Never report a planned action as completed.
5. **Domain-specific tests:** A positive and a boundary prompt are only a beginning. Add regression, malformed/incomplete input, tool-unavailable, partial-project, adversarial-input, and cross-skill hand-off cases where relevant.
6. **Real execution evidence:** Record actual host/model/version/OS/toolkit revision, redacted transcript, objective review, test evidence, and known limitations. Mechanical phrase matching alone is not quality certification.
7. **Human-built and vibe-coded codebases:** Validate with both project origins. Quality criteria should be based on application behavior and evidence, not assumptions about how code was authored.

## Sequential development order

The order below is a proposed implementation order, not a claim that users must invoke skills in this order. Users remain free to choose any one skill or subset at runtime.

| Order | Skill | Why it is developed at this point | Freeze gate |
|---:|---|---|---|
| 1 | `project-memory` | Establishes reliable project context, decisions, and hand-offs for subsequent work; also has preliminary real-host observations to build upon. | Greenfield/existing-project tests, privacy and stale-memory boundaries, cross-agent hand-off, real invocation, human review. |
| 2 | `architecture-diagrams` | Creates evidence-based system understanding used by backend, security, docs, and operations skills. | Multiple diagram types, source traceability, syntax/render validation, unknowns/failure-path tests. |
| 3 | `database-backend-architect` | Deepens data and API foundations before security and implementation testing. | Schema/authorization/migration/transaction scenarios, tenant-boundary and recovery tests. |
| 4 | `security-auditor` | Provides a critical quality gate for real applications and protects the later implementation/launch stages. | Authorized synthetic lab, positive and boundary execution, reproducible findings, regression/retest evidence. |
| 5 | `automated-qa-testing` | Establishes reliable test design and verification practices for the rest of the toolkit. | Unit/API/E2E/regression strategy, failure/flaky/tool-unavailable cases, real test report. |
| 6 | `ux-accessibility-auditor` | Establishes behavior, usability, responsive and accessibility acceptance criteria. | Real browser/keyboard/AT evidence, critical journey coverage, WCAG limits accurately stated. |
| 7 | `ai-humanizer` | Improves visual quality while using UX/accessibility requirements as guardrails. | Real component-level change, visual/responsive review, preserved functionality and tokens. |
| 8 | `performance-optimizer` | Uses a stable application and test baseline to perform measured optimization. | Comparable baseline/retest, field/lab distinction, no functional/accessibility regressions. |
| 9 | `seo-geo-optimizer` | Applies discoverability and indexing checks to stable routes/content. | Crawl/metadata/schema/localization evidence and migration/partial-crawl tests. |
| 10 | `api-documentation-engineer` | Documents implementation and data contracts once API boundaries are well established. | Generated/validated spec, source traceability, tested examples and error/auth contract. |
| 11 | `devops-deployment-engineer` | Prepares reproducible builds and controlled delivery from verified project configuration. | Safe CI/release gates, artifact evidence, staging and recovery drills. |
| 12 | `maintenance-monitoring-engineer` | Builds actionable operations and recovery practices around the delivery architecture. | Alert/runbook ownership, restore drill, incident/recovery scenario evidence. |
| 13 | `ip-protection` | Reviews browser/server exposure, build artifacts, repository history, and asset provenance. | Synthetic secret fixtures, redacted evidence, source map/history cases, license/provenance review. |
| 14 | `competitor-intelligence` | Develops research rigor for product decisions and evidence-based differentiation. | Dated source corpus, sampling/confidence rubric, reproducible opportunity synthesis. |
| 15 | `product-naming` | Applies research methodology to candidate names and market/language suitability. | Language checks, dated domain/registry research scope, similarity and uncertainty tests. |
| 16 | `brand-identity` | Converts validated product/audience positioning into a usable and implementable identity system. | Distinct territories, token implementation, accessibility, responsive and asset checks. |
| 17 | `saas-monetization-architect` | Designs commercial packaging and robust billing/entitlement behavior. | State/event matrix, idempotent webhook and failure tests, entitlement enforcement boundaries. |
| 18 | `analytics-conversion-optimizer` | Instruments measurable product outcomes after behavior, events, privacy, and business model are understood. | Event contract, consent/privacy, data QA, experiment decision and statistics boundary tests. |

## One-skill-at-a-time freeze protocol

Only one skill is active at a time.

For each cycle:

1. Record the active skill ID and exact starting commit.
2. Inspect only that skill, its necessary supporting resources, and relevant tests/evaluation files.
3. Write the skill-specific acceptance plan before changing the canonical instructions.
4. Improve the active skill and its supporting material. Do not edit the other 17 canonical skill directories.
5. Run relevant repository checks plus the active skill's focused tests.
6. Execute positive, boundary, and realistic task tests on an authorized disposable or human-built project.
7. Record exact host/model/version/OS/toolkit revision, outputs, evidence, test results, human review, and limitations.
8. Freeze the skill only when all required gates pass. Record the frozen commit/hash and evidence. If it fails, keep it active and fix it; do not move on.
9. Start the next skill only after the freeze record is complete.

A frozen skill is not casually changed during another skill's cycle. Any required correction must be an explicit change request, with impact analysis and regression tests against its freeze evidence.

## Architecture Diagrams development status

- **Status:** Content/package frozen for sequential development at the recorded acceptance revision `10c6738803e37aaff59914ac8100b7ea1c0f5f21`; the acceptance-document-only close-out is `447b210cc368262639528b7a9bb8ccb47a14f8d2`.
- **Package:** canonical Skill, five references, three templates, 32 package-local scenarios (16 positive / 16 boundary), and the synthetic Studio Booking fixture.
- **Automated evidence:** 19 dedicated test methods; final package revision CI run #299 passed all 11 jobs; one completed Python 3.12 Linux job reports 158 tests and OK; Mermaid CLI 12.2.0 rendered all eight reference diagrams.
- **Real-agent qualification:** four mode sessions were executed in the Claude Desktop Code tab. Three outputs are in the local git-ignored record but remain `not-reviewed`; complete raw-output capture for Greenfield and Existing Project Discovery is not present in that record. Keep these limitations visible.
- **Host boundary:** this is not Claude Code CLI or six-host runtime certification. Installer coverage is not runtime discovery/invocation proof.
- **Freeze rule:** do not change its canonical package, references, templates, fixtures, or cases during another Skill's cycle unless a verified defect or separately approved change request requires it.

## Active skill and status

**Current authoritative state — 2026-12-15.** This block supersedes the earlier cycle snapshots below when they describe a Skill as active.

### Complete / Frozen Skills

| Skill | Frozen package revision | Current canonical `SKILL.md` blob |
|---|---|---|
| Project Memory | `46471d1723b433589a06f3d0607e2db996238cc9` | `3f3f5f377331b497eba7852be25e7cdfcd3c3c22` |
| Architecture Diagrams | `10c6738803e37aaff59914ac8100b7ea1c0f5f21` (acceptance close-out `447b210cc368262639528b7a9bb8ccb47a14f8d2`) | `23cea6a2ff839119448a9db065170f5dda269009` |
| Database & Backend Architect | `e6a595d4edcf8b47ef75ca1a9103a4698c0dbac8` | `d1ebcc0b2d4c37a3db818e6c120ea1febc0e7913` |
| Security Auditor | package implementation `efb7944d886689fe231289554602a192ae8e5345`; CI remediation `172daf3b51f175e6d4d1065c8c869006d3f7ce8a`; final freeze record `66b087fe979eea864d7aad94d80a5b4bdc288b88` | `d46b2ef2fa542e6bf3e5d81849b9eaf91c612141` |

All four acceptance records are marked **COMPLETE / FROZEN**. Their canonical Skill files were re-read on the current branch and their blob hashes recorded above. Do not edit these four packages, references, templates, fixtures, cases, or dedicated tests during another Skill's cycle. Any exception requires an explicit defect/change request, impact analysis, and regression review against the relevant freeze record.

The latest branch-head CI at `66b087fe979eea864d7aad94d80a5b4bdc288b88` completed successfully: [Run #370](https://github.com/mr3L4ck/open-webcraft-toolkit/actions/runs/49662812593), **11/11 jobs successful**, including macOS `macos-26-intel`, Mermaid rendering, and Required CI gate.

### Current active Skill

- **Active Skill:** `automated-qa-testing` (sequential order 5) — initial implementation and repository CI PASS at `d1f88d4a0232762fe9f551b4bfd86c681305d7aa`; a follow-up Output Evaluator CLI regression test is added after that run and awaits fresh CI; final real-agent acceptance remains open.
- **Engine policy:** existing project runner first; Vitest for suitable JS/TS unit/component work; Playwright preferred for new suitable browser E2E; Cypress first-class alternative; other stacks use configured native test-runner adapters.
- **Initial package build:** canonical workflow, five reference playbooks, five templates, 24 package-local eval cases compatible with the existing OWCT Output Evaluator, a loopback-only Python synthetic booking app, and package/evaluator/API regression tests are present. GitHub Actions run #374 passed on `d1f88d4`; the additional evaluator-CLI regression test has been authored and will receive its own CI run before being reported as passed.
- **Evidence limits:** four Claude Code real-agent reviews remain pending. Repository CI and synthetic HTTP/API fixture tests are PASS; no Playwright/Cypress browser runtime PASS, external-app certification, or untested-host behavior is claimed.
- **Starting revision:** `66b087fe979eea864d7aad94d80a5b4bdc288b88`.
- **Starting canonical SKILL SHA-256 blob:** `4109997aea0dbe00e6d489344c03fc32664e3855`.
- **Acceptance plan:** `docs/automated-qa-testing-acceptance.md`.
- **Initial package inventory:** one canonical `SKILL.md` only; no dedicated references, templates, package-local eval directory, or dedicated test module were present at cycle start.
- **Shared evaluation baseline:** 57 cases, blob `013f222f8858e10b4f88db570ed69510d8e3b552`; it contains two brief Automated QA cases and remains frozen. New QA scenarios must be package-local.
- The other 13 not-yet-active Skills remain frozen. Only Automated QA Testing and directly necessary supporting resources, package-local fixtures/evals/tests, acceptance records, and this roadmap may change in this cycle.

### Freeze protocol and evidence boundaries

The one-skill-at-a-time protocol above remains mandatory: preserve other Skill packages and the shared 57-case baseline; run focused and full Required CI; capture positive/boundary evaluation and Claude Code real-agent evidence; and freeze only after every gate is verified.

All six agent hosts remain supported targets under the portable package/installer conventions. Real-agent behavioural evaluation remains centralized on the owner's Claude Code environment. Do not claim runtime PASS for an untested host. Test websites and web applications only; native Android/iOS and unrelated desktop software remain out of scope.

## Important release rule

Do not merge the preview PR or publish v1.0 merely because the audit and skill files exist. The full release, branding, README polish, license review, installation guide, and host support claims should follow the skill-development programme and use verified evidence. Security and licensing review must still be completed before release; an MIT licence does not grant ownership of third-party assets or waive licence obligations.


## Project Memory upgrade batch — 2026-12-10

The Project Memory capability expansion was completed and frozen for the sequential development programme on the feature branch.

Upgrade content:
- Reframed the skill as a project-context lifecycle manager, not merely a five-file generator.
- Added operating modes for existing-project initialization, greenfield initialization, resume/reconciliation, incremental maintenance, read-only audit, and cross-agent handoff.
- Added bounded automatic updates for routine evidence-backed memory changes and explicit owner-approval boundaries for accepted decisions, destructive history/file actions, owner customizations, public-repository disclosure, and sensitive details.
- Clarified global skill installation versus project-local memory storage.
- Added an evidence/freshness/conflict model and incremental-maintenance triggers.
- Expanded all five project-memory templates and synchronized the installed bundle with maintainer copies.
- Added dedicated deep-inspection and task-boundary/lifecycle playbooks: end-to-end journey tracing, server-side authorization and data-lineage maps, evidence coverage, idempotent refresh, explicit background-hook limitations, and stage evidence gates.
- Added bundled references for update authorization, project inspection, and provider-neutral cross-agent handoff.
- Expanded Project Memory evaluations to 23 focused scenarios; total scenario definitions are now 57.

Final local acceptance PASS (2026-12-10): the target commit archive was installed into the in-scope BookNest project using the Skill Manager. Dry-run showed one intended replacement, the prior install was preserved as `.owct-backup`, installer verification returned OK, and all 12 relative paths/SHA-256 hashes matched. The Fastify version layers were corrected in PROJECT.md, ARCHITECTURE.md, and STATUS.md only; before/after review showed exactly those three files changed, owner text was preserved, DEC-001/002 remained Accepted, DECISIONS/SECURITY hashes were unchanged, and source/tests/dependencies/Git/parent-scope installation were untouched. Project Memory is now frozen for sequential skill development; future changes require an explicit change request and regression impact review. This does not certify all six agent hosts.


## Frozen Database & Backend Architect — 2026-12-11

The Database & Backend Architect package is frozen at exact revision `e6a595d4edcf8b47ef75ca1a9103a4698c0dbac8`. Its acceptance record documents the four Claude Code exercises, owner review, 11/11 required CI jobs, 168 passing tests, the 17-path scope audit, and all qualification limits. The 28 unexecuted package-local scenarios and five untested host surfaces remain unverified; no live database operation or security/concurrency test is claimed.

## Previous skill cycle — Security Auditor (completed and frozen 2026-12-15)

Security Auditor was the fourth sequential Skill cycle. Its package, acceptance record, scoped CI remediation, and final Required CI all passed. The final freeze record is `docs/security-auditor-acceptance.md`; see the authoritative current-state block above. Its implementation, 40-case suite, 14-case high-impact specification, 20-case real-app specification, and evidence limitations are retained as historical records.

## Six-host support with Claude Code-only runtime testing — 2026-12-12

The owner clarified that all six agent hosts remain supported targets, while real-agent behavioural exercises will be run only in Claude Code. This supersedes the mistaken Claude-Code-only support note added earlier on this date. Preserve the existing six-host package and installer design. Do not claim an individual runtime PASS for an untested host; record automated/installer PASS and runtime evidence as separate statuses. Project Memory, Architecture Diagrams, Database & Backend Architect, and Security Auditor are now frozen; Automated QA Testing is the next active Skill.


## Security Auditor historical work record — 2026-12-14 to 2026-12-15

- Cycle Skill: `security-auditor` (fourth upgrade cycle; now COMPLETE / FROZEN).
- Intended users include AI-assisted/vibe coders, human developers, and teams maintaining mixed-origin web applications; the same evidence standards apply regardless of code author.
- Scope exclusively websites and web applications. Native mobile, desktop software, and unrelated infrastructure/network penetration testing are excluded.
- Only this package and directly required package-local references, templates, evals, synthetic fixture, dedicated tests, and acceptance record may change. All other Skills remain frozen.
- Shared `evals/cases.json`, other Skills/resources, shared orchestrator/installer behavior and unrelated docs remain frozen unless a concrete compatibility defect is demonstrated and separately approved.
- Active verification requires target-specific Rules of Engagement; production/third-party testing is not implied.
- Evaluation scenarios are specifications, not executed agent outputs. Real-agent behavioral testing remains Claude Code-only; no per-host runtime certification is implied.
- Completion requires package tests, full Required CI, preservation verification, owner review and evidence-accurate acceptance.
