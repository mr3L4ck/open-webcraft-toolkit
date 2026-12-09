# Architecture

## Layers

1. **Agent interface:** Codex, Claude Code, OpenCode, Cursor, VS Code (Copilot harness), Antigravity CLI, and other hosts. Paths and tools vary by host/version.
2. **Skill layer:** eighteen independent SKILL.md packages with workflow, safety boundaries, inputs, output contract, acceptance criteria, and worked example.
3. **Evaluation layer:** provider-neutral positive and boundary scenarios in evals/. Static validation checks fixture coverage; behavioral evaluation requires actual host/model runs.
4. **Orchestration layer:** routing/sequencing rules in orchestrator/. This is a workflow contract, not a daemon.
5. **Automation layer:** scripts in scripts/. The Skill Manager writes only to selected installation targets; validators and project preflight are read-only.
6. **Memory layer:** owner-editable Markdown files under .project-memory/ in the user's project.

## Lifecycle sequence

1. Project Memory: load context and record current state.
2. Competitor Intelligence / Product Naming / Brand Identity: optional discovery.
3. Architecture Diagrams and Database & Backend Architect: map verified systems and data.
4. UX & Accessibility Auditor and AI Humanizer: assess experience.
5. Automated QA & Testing: establish regression coverage.
6. Security Auditor and IP Protection: review vulnerabilities and exposure.
7. Performance and SEO/GEO: optimize measurable speed and discoverability.
8. DevOps & Deployment: plan a safe release and recovery.
9. Analytics & Conversion and SaaS Monetization: optional business tracks.
10. API Documentation and Maintenance & Monitoring: prepare handover and operations.
11. Apply approved changes in small batches; re-test and update memory.

Skills remain individually invocable. Optional tracks must not be forced into unrelated tasks.

## Shared artifacts

- .project-memory/PROJECT.md: product, users, stack, setup, constraints.
- .project-memory/DECISIONS.md: dated decision log.
- .project-memory/STATUS.md: completed/in progress/blocked/next.
- .project-memory/ARCHITECTURE.md: verified architecture.
- .project-memory/SECURITY.md: risks and review status; never secrets.

## Implementation boundary

The Skill Manager and validators are executable local tools. The multi-skill orchestrator remains documented routing guidance; it does not invoke agent APIs or coordinate background model calls. No mandatory provider key or hosted service is required.
