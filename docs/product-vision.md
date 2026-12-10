# Product Vision and Product Requirements

## Product definition

Open WebCraft Toolkit is a free, open-source, provider-neutral, agent-native toolkit for building, improving, reviewing, launching, and maintaining real websites and web applications.

It is not an AI model, a hosted website builder, or an agent application. It supplies reusable, high-quality Agent Skills and a coordination layer. The selected agent (Codex, Claude Code, OpenCode, Cursor, VS Code with the GitHub Copilot agent harness, or Google Antigravity CLI) performs the work using the tools and permissions available in that host.

The product must feel like one coherent professional toolkit, not merely a directory containing 18 unrelated prompt files.

## Core user journeys

### Journey A — Set up the toolkit

A user opens their chosen supported AI agent and provides the public repository URL:

`https://github.com/mr3L4ck/open-webcraft-toolkit.git`

The user asks the agent to set up Open WebCraft Toolkit for that agent.

The intended setup experience is:

1. The agent checks whether the toolkit is already available in the current workspace. If not, it obtains the public repository only after the host permits the necessary network operation.
2. The setup flow identifies the active host from reliable host context. If it cannot identify the host confidently, it asks one concise question instead of guessing.
3. **Global/user-level installation is the default and primary experience.** The 18 skills are installed once into the selected agent's user-level discovery directory, so they are available across the user's projects. Project-level installation remains an explicit advanced alternative only when requested.
4. It previews the changes, installs all 18 canonical skills to the correct user-level host discovery location, and verifies the result.
5. It reports the host, scope, installed skill count, destination, verification results, and any limitation.
6. Re-running setup is idempotent. It must not duplicate packages, overwrite user changes without explicit authorization, or remove files it does not own.

The setup flow must not claim that it can install the agent application, sign in to an account, create credentials, grant host permissions, or bypass a host approval prompt. Those remain under the user's control.

### Journey B — Build or improve a website/web app

After setup, the user describes the desired outcome in ordinary language. They can explicitly choose:

- **ALL:** coordinate all 18 skills.
- **SELECTED:** coordinate any named subset, including one, two, or more skills.
- **ONE:** use one named skill only.
- **AUTO:** recommend the smallest relevant skill set from the user's request, then state the selection before work begins.

The agent inspects the actual project, reads the selected canonical skill files, checks the current Git state, and explains the work plan before making changes. Once authorized, it carries out the applicable work using the host's available file, terminal, browser, and other tools.

The workflow is dependency-aware. In ALL mode, every skill is accounted for: it either contributes a deliverable or is explicitly marked not applicable with a reason. A skill must never be silently omitted. Analysis-only skills must not invent implementation work merely to appear active.

The agent must preserve existing project behavior, make reversible changes, run relevant checks, inspect the final diff, and report evidence and limitations. Production, destructive, paid, privacy-sensitive, and externally visible actions require explicit approval.

### Journey C — Use a focused skill

A user can ask for a focused task such as:

- "Use Security Auditor and Automated QA to review this login flow."
- "Use Brand Identity and AI Humanizer to improve this landing page."
- "Use Database Backend Architect, API Documentation Engineer, and Security Auditor to review this backend."

Only the requested skills should be loaded and coordinated, unless the user authorizes additional skills.

## The 18-skill quality standard

Every canonical skill must be independently useful and sufficiently detailed to guide a capable coding agent through a professional task. A skill is not complete merely because it has a name, description, or generic checklist.

Each skill package must contain, where relevant:

1. Clear mission, triggers, non-goals, and when not to use it.
2. Required project inputs and evidence to inspect before making claims.
3. A detailed, ordered workflow with decision points and prerequisites.
4. Separate analysis, recommendation, implementation, and verification behavior where appropriate.
5. Safety, authorization, privacy, data-handling, and approval requirements.
6. Concrete deliverables, suggested file locations, and reusable formats or templates.
7. An explicit output contract and measurable acceptance criteria.
8. Failure modes, edge cases, dependency hand-offs, and recovery guidance.
9. A realistic positive example and a boundary example.
10. A focused evaluation set that tests both task quality and safe behavior.

Skill instructions must be specific to their domain. Repeating the same generic workflow with a different title is not sufficient. Recommendations must be evidence-backed, and unknowns must remain explicit.

## Orchestration requirements

The coordination layer must:

- Parse the user's objective and selection mode (AUTO, ONE, SELECTED, or ALL).
- Discover the actual installed skill packages rather than rely only on a hard-coded list.
- Read the complete selected skill instructions before execution.
- Apply dependency-aware sequencing and make hand-offs explicit.
- Prevent contradictory or duplicate work and reconcile conflicting recommendations.
- Track decisions, approvals, blockers, deliverables, test evidence, and unresolved risks.
- Ensure that ALL mode accounts for all 18 skills, including justified not-applicable outcomes.
- Produce one consolidated report without presenting an unexecuted plan as completed work.

The local planner and workflow state tools may assist the agent, but the chosen host remains responsible for actually invoking tools and carrying out the task. A plan generator or progress recorder must not be described as an autonomous agent executor.

## Host and installation requirements

Initial supported targets:

1. OpenAI Codex
2. Anthropic Claude Code
3. OpenCode
4. Cursor
5. VS Code with the GitHub Copilot agent harness
6. Google Antigravity CLI

Each host integration needs a current documented discovery location, a reliable installation/verification path, and versioned runtime evidence. Installer path tests alone do not prove that the host discovers or invokes a skill.

The setup layer should have a host-specific or reliably detected entry path, with a common canonical source in `skills/<skill-id>/`. Host-specific copies must not become divergent sources of truth.

## Safety and reliability requirements

- Default to global/user-level installation so skills are available across projects; retain project-scoped installation only as an explicit alternative.
- Preview filesystem changes before applying them.
- Preserve user-modified or unowned files.
- Provide a tested restore/rollback path for guarded replacements, including consistent ownership-manifest state.
- Make setup idempotent and safe to retry.
- Reject unsafe paths and symlinks where applicable.
- Never store credentials or real customer secrets in skills, memory files, workflow state, or evaluation reports.
- Do not silently install dependencies, change production settings, deploy, spend money, or contact third parties.
- Distinguish planned actions, completed actions, and verified outcomes.

## Evaluation and release evidence

The current 53 positive/boundary fixtures are scenario definitions, not completed agent outputs. Project Memory has 19 focused scenarios, including end-to-end architecture tracing, generated-code verification, task-boundary refresh, lifecycle evidence gates, and automatic-monitoring limits. The next quality system must add:

- Skill-specific acceptance tests and boundary tests.
- Cross-skill integration scenarios for ALL and SELECTED modes.
- Genuine recorded outputs with exact agent version, model, operating system, toolkit revision, date, and human review.
- Runtime discovery and invocation checks for every supported host.
- Regression tests for installer, backup, restore, manifest integrity, orchestration, and workflow recovery.
- Clear reporting that separates mechanical checks from semantic human review.

No skill or host should be called production-ready solely because its Markdown file exists or its installer test passes.

## Implementation roadmap

### P0 — Professionalize the 18 skills sequentially

- Audit all 18 skills and define a dependency-aware development order before editing them.
- Develop exactly one skill at a time. Only the active skill's canonical file, supporting resources, and dedicated tests/evals may change in that work cycle; the other 17 skills remain frozen and untouched.
- Expand the active skill into an evidence-driven, domain-specific professional capability, with reusable deliverables, failure handling, practical examples, and concrete acceptance tests.
- Validate the active skill against both AI-generated/vibe-coded projects and human-built existing projects where applicable.
- Freeze a skill only after its dedicated tests, boundary checks, real-agent invocation, and human review pass. Record the completed revision and evidence.

### P1 — Complete global setup and installer recovery

- Add an agent-driven setup entry flow that can obtain the repository, identify the host safely, preview installation, install all 18 skills globally at user scope, and verify them.
- Make global/user-level setup the standard path; keep project scope as an explicit advanced alternative.
- Add complete rollback that restores both package files and matching manifest metadata; test replacement failures and user-modified package protection.
- Test setup and recovery on clean disposable projects.

### P2 — Make orchestration genuinely useful

- Implement AUTO, ONE, SELECTED, and ALL selection behavior.
- Improve dependency and hand-off contracts between skills.
- Make ALL mode account for every skill and explain not-applicable decisions.
- Provide a simple natural-language start prompt that the agent can use without requiring the user to operate local Python commands.
- Produce an integrated final report grounded in actual changes and test results.

### P3 — Prove quality across supported hosts

- Run repeatable discovery and invocation tests on the six named host targets.
- Capture genuine positive, boundary, and multi-skill outputs.
- Perform human review for factuality, completeness, safety, implementation usefulness, and instruction adherence.
- Keep CI and release documentation aligned with observed evidence.

## Current baseline and honest status

The v0.3.0 preview currently contains 18 canonical skill files, a local Skill Manager, a plan-generating Orchestrator, a manual workflow-state recorder, 53 evaluation scenario definitions, and cross-platform installer/validator tests.

The present Orchestrator produces plans; it does not launch an agent. The Workflow Runner records operator-entered progress; it does not verify that an agent completed work. The output evaluator uses literal phrase screening and human-review fields; it is not semantic model evaluation.

The existing `--overwrite` path preserves a backup, and installation failure handling attempts to restore the prior package. There is not yet a user-facing rollback command that restores both the previous package and the manifest hash. A manual file-only restore can therefore leave the package marked modified by `verify`.

The 18 skill files already have a common structure and domain-specific content, but their existence and current fixtures do not prove professional task quality. They must be improved and tested individually before the toolkit is described as complete.

### P4 — Product packaging and stable release

- Complete the final README, branding/logo, user-facing setup guide, supported-agent requirements, and documentation using evidence from the finished skills and host tests.
- Review the license and third-party asset obligations; do not imply that an open-source license removes third-party obligations.
- Review the complete PR diff, verify the latest CI and host evidence, obtain maintainer approval, and only then merge and publish v1.0.

## Definition of done

The toolkit is ready for a stable release only when:

- Setup from the repository URL is documented and repeatable for each supported host.
- All 18 skills pass their individual quality and safety gates.
- ONE, SELECTED, AUTO, and ALL workflows behave as documented.
- Real website/web-app tasks have been completed and reviewed using the toolkit.
- Backup, restore, and manifest verification are consistent and tested.
- Host discovery and invocation claims are supported by versioned evidence.
- CI, documentation, release notes, and public claims match what has actually been verified.
