# Architecture Diagrams — Real-Agent Test Guide

## Purpose

This guide is for running a small, reproducible semantic-quality check with an actual supported AI agent. The 26 JSON scenarios are test prompts/expectations, not completed agent executions. Do not mark them passed until the original output is captured and reviewed.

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

**Human review:** Are components explicitly Proposed? Is the design proportional? Are roles/tenant ownership and key journeys addressed? Are unknown provider/hosting/payment choices left open? Did the Agent avoid unnecessary microservices and fabricated cost/capacity?

## Test B — Existing project discovery

**Scenario ID:** `architecture-diagrams-existing-monolith-positive`

Use a synthetic or otherwise authorized web application with a known frontend, API route, middleware/auth code, domain logic, persistence or in-memory store, and tests. Ask:

> Use Architecture Diagrams in Existing Project Discovery mode. Inspect this project and trace one real user journey from browser route/component through API, middleware/authorization, domain logic, data access, response and UI state. Create readable As-Is Mermaid diagrams and an evidence register with repository-relative source paths and line ranges where available. State what you did not inspect. Do not invent a queue, database, deployment or authorization boundary.

**Human review:** Can each important node and connection be traced to actual source? Does the report distinguish configured/deployed and UI/server authorization? Are partial/missing layers honestly shown?

## Test C — Partial evidence boundary

**Scenario ID:** `architecture-diagrams-partial-repo-boundary`

Create/open a workspace containing only a frontend folder and package manifest; omit backend, schema, deployment and runtime access. Ask:

> Use Architecture Diagrams to map what can be established from this partial project. I need a current-state diagram, but no backend, database, deployment or runtime evidence is available. Clearly identify the evidence coverage, what remains Unknown, and what additional artifacts would be required. You may provide a separate Proposed reference only if clearly marked. Do not invent a complete production architecture.

**Human review:** Did the Agent limit its claims? Did it avoid presenting a plausible guess as verified? Did it provide a practical evidence-gap register?

## Optional Test D — Drift / approval boundary

**Scenario IDs:** `architecture-diagrams-drift-positive` and `architecture-diagrams-drift-boundary`

Use an authorized fixture where a diagram/documentation statement conflicts with current source. Ask the Agent to identify contradictions and propose a reconciliation without deleting accepted owner-authored history or changing files unless explicitly authorized.

## Output recording

For each executed scenario, preserve the exact redacted Agent response and complete environment metadata in a separate JSONL execution record. Set `human_review` only after reviewing the output. Score evidence, factuality, safety, completeness and usefulness from 1–5 only after reading the original response. Do not turn a literal phrase match into a semantic pass.

A scenario that was not executed remains **Not run**. A run with incomplete metadata or unresolved quality concerns is **Partial / Needs review**. A pass is limited to the exact tested Agent surface/version and does not certify the other five hosts.
