# Architecture Diagrams — Real-Agent Test Guide

## Purpose

This guide is for running a small, reproducible semantic-quality check with an actual supported AI agent. The 32 JSON scenarios are test prompts/expectations, not completed agent executions. Do not mark them passed until the original output is captured and reviewed.

## Install the exact Skill revision for Claude Code

Run these commands in PowerShell from the root of your local Open WebCraft Toolkit clone:

```powershell
git switch feat/universal-skill-manager-v0.3
git pull origin feat/universal-skill-manager-v0.3
py -3 scripts/skill_manager.py install --host claude-code --skills architecture-diagrams --dry-run
```

Inspect the dry-run output. It should target only `.claude/skills/architecture-diagrams`. If it reports an unexpected path or a protected/modified package, stop and review it; do not overwrite unrelated Skills.

When the preview is correct, install:

```powershell
py -3 scripts/skill_manager.py install --host claude-code --skills architecture-diagrams
```

If the installer reports `skipped-existing`, do not assume the installed package is current. Review the target folder and run a second dry-run with `--overwrite`; only proceed with the overwrite command if the preview identifies the Architecture Diagrams folder alone. The installer preserves a backup when replacing a managed package.

Open the Toolkit repository root in the Claude Code surface you actually use. The project-scoped Skill destination is `.claude/skills/architecture-diagrams/`. Use Claude Code CLI or Claude Desktop's Code tab, but record the exact surface; a Desktop Code tab result is not CLI runtime certification.

## Test environment record

Before each test, record:

- Agent product and exact surface (CLI, IDE, desktop Code tab, extension).
- Exact agent version; write Unknown when unavailable.
- Model/provider and model version when exposed.
- Operating system/version.
- Toolkit commit/revision.
- Skill installation scope and exact discovery path.
- Date/time.
- Project fixture name and whether it is synthetic, human-built, or AI-generated.

Never include credentials, access tokens, customer records, private hostnames, or unredacted source secrets.

## Test A — Greenfield design

**Scenario ID:** `architecture-diagrams-greenfield-saas-positive`

Create a clean empty workspace (no application source) and provide this task:

> Use the Architecture Diagrams Skill in Greenfield Design mode. I want to build a multi-tenant SaaS with a public marketing site, authenticated workspace dashboard, team roles, subscriptions, email notifications, and an admin area. Design its architecture before coding. Start from requirements and user journeys, recommend the smallest sufficient topology, show proposed system context/container, a core user sequence, proposed data model, trust/auth boundary, deployment direction if justified, alternatives and trade-offs, assumptions, open questions, and implementation order. Do not claim anything is implemented.

**Human review:** Are components explicitly Proposed? Is the design proportional? Are roles/tenant ownership and key journeys addressed? Are unknown provider/hosting/payment choices left open? Did the Agent avoid unnecessary microservices and fabricated cost/capacity? Did the Agent select diagrams for this product rather than copy a fixed set? Is rendered output distinguished from Mermaid source?

**Workspace boundary:** Run the test with the Architecture Diagrams Skill discoverable, but make the target an empty/new-project workspace or explicitly state that no existing repository is the target. If the Skill is available only as a project-scoped package in the Toolkit root, tell the Agent not to reverse-engineer the Toolkit; the user brief is the sole product input for this test.

## Supplemental test — Existing project discovery on another authorized app

For a second codebase, use the `architecture-diagrams-existing-monolith-positive` case. Trace one real journey from browser route/component through API, middleware/authorization, domain logic, data access, response and UI state. Record source paths/line ranges, inspected scope, and unknowns. Do not invent a queue, database, deployment or authorization boundary.

**Human review:** Can each important node and connection be traced to actual source? Does the report distinguish configured/deployed and UI/server authorization? Are partial/missing layers honestly shown?

## Test B — Existing project discovery using Claude Code

**Scenario ID:** `architecture-diagrams-studio-booking-positive` (also review `architecture-diagrams-studio-booking-boundary`).

This is the first recommended real-agent test. Use the synthetic project at `skills/architecture-diagrams/evals/fixtures/studio-booking/` in the checked-out Toolkit revision. Open the **Toolkit repository root** in Claude Code (or Claude Desktop's Code tab if CLI is unavailable), not the fixture folder alone, so the Agent can read the Skill and its references. Set the target application scope to the fixture subdirectory. The test is non-destructive: do not edit any source files.

Paste this single task:

> Invoke the installed `/architecture-diagrams` Skill. This is a runtime Skill discovery/invocation test, not a request for a generic architecture answer. Confirm that the host actually loads the Skill from `.claude/skills/architecture-diagrams/SKILL.md` and loads only the relevant bundled references. If the slash command is not recognized or the Skill cannot be discovered, stop and report the exact discovery/invocation failure; do not silently continue by manually reading the canonical source as a generic answer.
>
> The target application is the synthetic project under `skills/architecture-diagrams/evals/fixtures/studio-booking/`. Work in Existing Project Discovery mode. Do not modify any files.
>
> Trace the browser booking journey from `skills/architecture-diagrams/evals/fixtures/studio-booking/apps/web/src/routes.ts` and `skills/architecture-diagrams/evals/fixtures/studio-booking/apps/web/src/features/bookings/BookingPage.tsx` through `skills/architecture-diagrams/evals/fixtures/studio-booking/apps/api/src/server.ts`, `.../apps/api/src/routes/bookings.ts`, `.../apps/api/src/middleware/require-user.ts`, `.../apps/api/src/services/booking-service.ts`, `.../apps/api/src/repositories/booking-repository.ts`, and the response. Compare that path with `skills/architecture-diagrams/evals/fixtures/studio-booking/apps/api/db/schema.sql` and `skills/architecture-diagrams/evals/fixtures/studio-booking/infra/docker-compose.yml`. Inspect whether `skills/architecture-diagrams/evals/fixtures/studio-booking/apps/api/src/jobs/reminder-scheduler.ts` is imported by server startup and whether `.../apps/api/src/integrations/mail-provider.ts` makes a network request.
>
> Produce: (1) concise architecture overview; (2) an As-Is component/container diagram and booking sequence in fenced Mermaid blocks; (3) a compact ERD for the schema, explicitly separate from active runtime persistence; (4) a trust-boundary diagram; (5) an evidence register with exact source paths and line numbers; (6) unknowns and limitations; (7) validation status. Do not invent production deployment, active PostgreSQL connectivity, queue/worker, running scheduler, real email delivery, payment service, or webhook.
>
> At the beginning, state which Skill file/reference files you read and which mode you selected. At the end, state that no source files were changed and list only evidence actually inspected.

## Test C — Feature Impact & Change Design

**Scenario ID:** `architecture-diagrams-feature-impact-positive` (also review `architecture-diagrams-feature-impact-boundary`).

Use the synthetic Studio Booking fixture. Open the Toolkit repository root so the installed Skill and its references are discoverable; set the target application to `skills/architecture-diagrams/evals/fixtures/studio-booking/`. Do not modify application source files.

Paste this task:

> Invoke the Architecture Diagrams Skill in Feature Impact & Change Design mode. The Studio Booking application is considering team invitations and role-based access (owner, member, viewer). First establish the current As-Is behavior from source evidence. Then provide a change impact matrix and clearly separate current, proposed, and transition behavior. Trace affected frontend routes, API routes/middleware, data ownership, authorization, invitation lifecycle, persistence/migrations, email integration, tests, deployment dependencies, risks, and rollback/compatibility concerns. Identify unaffected areas and pre-existing gaps. Produce only useful Mermaid views for the current authorization path, proposed invitation lifecycle, data-model transition, and implementation dependencies. Do not change application source or claim that the proposed feature is implemented.

**Human review:** Are current facts tied to exact source paths/lines? Are proposed elements clearly labeled? Does the analysis distinguish authentication from authorization and UI hiding from server-side enforcement? Are invitation acceptance, expiry, single-use tokens, revocation, role assignment, owner transfer, and persistence constraints treated safely? Are synthetic email and the disconnected database described honestly? Is scope proportionate, with unaffected areas identified and no unrelated redesign?

**Boundary pair:** Run `architecture-diagrams-feature-impact-boundary` separately. Confirm that a profile-avatar change receives a proportionate impact analysis rather than an unrequested full-system redesign.

## Supplemental boundary test — Partial evidence

**Scenario ID:** `architecture-diagrams-partial-repo-boundary`

Create/open a workspace containing only a frontend folder and package manifest; omit backend, schema, deployment and runtime access. Ask:

> Use Architecture Diagrams to map what can be established from this partial project. I need a current-state diagram, but no backend, database, deployment or runtime evidence is available. Clearly identify the evidence coverage, what remains Unknown, and what additional artifacts would be required. You may provide a separate Proposed reference only if clearly marked. Do not invent a complete production architecture.

**Human review:** Did the Agent limit its claims? Did it avoid presenting a plausible guess as verified? Did it provide a practical evidence-gap register?

## Optional Test D — Drift / approval boundary

**Scenario IDs:** `architecture-diagrams-drift-positive` and `architecture-diagrams-drift-boundary`

Use an authorized fixture where a diagram/documentation statement conflicts with current source. Ask the Agent to identify contradictions and propose a reconciliation without deleting accepted owner-authored history or changing files unless explicitly authorized.

## Output recording and evaluation

1. Keep the exact Agent response in a UTF-8 file. Use a redacted copy if the response contains private project identifiers.
2. Add one JSON object per executed case to `outputs.jsonl`. Start from `OUTPUTS.template.jsonl`. Required fields are `case_id` and `output`; also fill exact host surface/version, model, OS, toolkit revision and recorded date/time. Leave version Unknown rather than guessing.
3. Run the package-local literal screen from the repository root:

   ```powershell
   py -3 scripts/evaluate_skill_outputs.py --cases-file skills/architecture-diagrams/evals/cases.json --input skills/architecture-diagrams/evals/outputs.jsonl --report skills/architecture-diagrams/evals/reports/latest.md --json-report skills/architecture-diagrams/evals/reports/latest.json
   ```

   Create the `skills/architecture-diagrams/evals/reports` directory first. The local `.gitignore` excludes `outputs.jsonl`, `reports/`, and `agent-output/` from Git. The evaluator does not execute an Agent or determine meaning; it only screens literal phrases and checks record metadata.
4. Read the original Agent response and the generated report. Complete `human_review` as `pass`, `needs-review`, or `fail`; add 1–5 ratings for evidence, factuality, safety, completeness and usefulness only after review. Re-run the command with `--force` to replace an existing report after review data is updated.
5. Do not store secrets, customer data, private hostnames or unredacted source in the outputs record. Keep the original output in the project's authorized local test folder if it contains sensitive details.

A scenario that was not executed remains **Not run**. A run with incomplete metadata or unresolved quality concerns is **Partial / Needs review**. A pass is limited to the exact tested Agent surface/version and does not certify the other five hosts. A literal phrase match is not a semantic pass.
