# Architecture

## Layers

1. **Agent interface:** Codex, Claude Code, OpenCode, Cursor, VS Code (Copilot harness), Antigravity CLI, and other hosts. Exact discovery paths and tool support vary by host/version.
2. **Skill layer:** eighteen independent `SKILL.md` packages in `skills/`.
3. **Orchestration layer:** routing and sequencing rules in `orchestrator/`; this is a workflow contract, not a background daemon.
4. **Automation layer:** small local scripts in `scripts/`. Scripts do not call external services.
5. **Memory layer:** portable Markdown/JSON files under `.project-memory/` in the user's project.

## Orchestration sequence

For a new or existing web app, the recommended integrated sequence is:

1. Project Memory: load context and record current state.
2. Competitor Intelligence / Product Naming / Brand Identity: optional discovery tracks.
3. Architecture Diagrams and Database & Backend Architect: map verified system and data flows.
4. UX & Accessibility Auditor and AI Humanizer: assess usability and visual quality.
5. Automated QA & Testing: establish regression coverage.
6. Security Auditor and IP Protection Advisor: review vulnerabilities and exposure.
7. Performance and SEO/GEO: optimize measurable speed and discoverability.
8. DevOps & Deployment: plan a safe release and rollback.
9. Analytics & Conversion and SaaS Monetization: optional product/business tracks.
10. API Documentation and Maintenance & Monitoring: prepare handover and operations.
11. Apply approved changes in small batches; re-test and update memory.

Skills may be invoked individually at any time. The orchestrator must not force optional research skills into a task that does not need them.

## Shared artifacts

- `.project-memory/PROJECT.md`: project purpose, stack, commands, constraints.
- `.project-memory/DECISIONS.md`: dated decision log.
- `.project-memory/STATUS.md`: current state, completed work, blockers, next steps.
- `.project-memory/ARCHITECTURE.md`: verified architecture notes.
- `.project-memory/SECURITY.md`: known risks and review history; never store secrets.

## Cross-agent strategy

Keep the canonical skill content in `skills/<name>/SKILL.md`. Add thin, documented adapters or installation instructions only where a host requires a different discovery path. Avoid maintaining divergent copies of skill instructions. Compatibility must be tested against each agent's current documented skill support before claiming support.
