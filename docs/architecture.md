# Architecture

## Layers

1. **Agent interface:** Codex, Claude Code, OpenCode, Cursor, VS Code Copilot harness, Antigravity CLI. Paths and tools vary by host/version.
2. **Skill layer:** 18 independent SKILL.md packages with workflows, safety boundaries, inputs, output contracts, and acceptance criteria.
3. **Evaluation layer:** 36 positive/boundary scenarios, static validation, and recorded-output phrase screening with human review.
4. **Orchestration layer:** dependency-aware plan generation for one, selected, or all skills; no model API or background agent runtime.
5. **Automation layer:** Skill Manager, validators, output evaluator, and read-only project preflight.
6. **Memory layer:** owner-editable Markdown files under .project-memory/ in the user's project.

## Lifecycle

1. Project Memory and baseline inspection.
2. Optional Competitor Intelligence, Product Naming, Brand Identity.
3. Architecture Diagrams and Database & Backend Architect.
4. AI Humanizer and UX & Accessibility Auditor.
5. Security Auditor, IP Protection, Automated QA & Testing.
6. Performance and SEO/GEO.
7. DevOps & Deployment, API Documentation, Maintenance & Monitoring.
8. Optional Analytics & Conversion and SaaS Monetization.
9. Integrate, retest, update memory, and hand off.

This is recommended routing, not a mandatory linear pipeline. Skills remain independently usable; irrelevant business tracks must not be forced into unrelated work.

## Implementation boundary

The Skill Manager and validators are executable local tools. The Orchestrator generates plans and hand-off prompts but does not invoke agent APIs, maintain background jobs, or autonomously coordinate model calls. No mandatory provider key or hosted service is required.
