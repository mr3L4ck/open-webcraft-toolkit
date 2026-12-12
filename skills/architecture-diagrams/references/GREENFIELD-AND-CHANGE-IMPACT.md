# Greenfield Architecture and Change-Impact Playbook

## A. Greenfield Design from a user prompt

Greenfield is the primary entry point whenever a user explains a new product they want to create. The product brief—not the currently open repository—is the design source of truth. Do not inspect unrelated toolkit/workspace source as if it were the target application.


### 1. Parse the prompt into a system brief

Extract what the user actually said. Do not silently turn missing requirements into facts.

| Concern | Questions |
|---|---|
| Product and outcome | What is being built and what user problem does it solve? |
| Audience and actors | Who are visitors, users, members, sellers, admins, operators, and external actors? |
| Roles and tenancy | Is it single-user, organization/workspace based, multi-tenant, marketplace, or public? What is stated versus unknown? |
| User journeys | What are the top tasks from entry to completion? |
| Core capabilities | What is required for first release versus later? |
| Content and frontend | Marketing pages, dashboard, account area, admin, CMS, localization, accessibility needs? |
| Data | What important records exist? Who owns them? What is sensitive, retained, or deleted? |
| Integrations | Payments, identity providers, email, storage, search, analytics, external APIs, webhooks? |
| Quality attributes | Availability, latency, scale, accessibility, privacy, security, recoverability, auditability? |
| Constraints | Budget, deadline, team skills, preferred stack/provider, hosting region, existing systems? |

Classify each item as Owner-stated, Assumption, Recommendation, or Unknown.

Create a compact **requirements-to-architecture trace** before drawing:

| Requirement / journey | Actor | Capability or domain | Data / trust impact | Diagram view that may be needed |
|---|---|---|---|---|

Include only requirements actually stated or explicitly assumed. Map each proposed component, data entity, external dependency, and important edge back to one or more requirement rows or a clearly labeled design decision. If a component has no requirement, risk, or operational reason, remove it or explain why it is retained.

Treat the first response as a useful architecture proposal, not an implementation spec. Do not invent exact routes, API payloads, table columns, vendor products, cloud regions, pricing, capacity, or service-level objectives unless supplied or explicitly requested as a proposed option. Mark implementation-level detail that needs validation during technical design.


### 2. Ask only architecture-changing questions

Ask one concise clarification when an unanswered choice materially changes boundaries or risk. Examples:
- Does each customer/workspace need isolated data and administration?
- Does the application take custody of funds or redirect payment to a provider?
- Must sensitive data remain in a specific region?
- Is real-time collaboration/streaming a core requirement or only a future possibility?
- Is there an existing identity/database/cloud platform that must be reused?

If a decision is not blocking, state a reversible assumption and show alternatives. Do not turn the interaction into a long intake questionnaire.

### 3. Choose the smallest-sufficient topology

Consider a modular monolith, static site, server-rendered application, SPA plus API, or managed/serverless design according to requirements. Distributed services are a deliberate choice, not a default.

Evaluate:
- Delivery and team complexity.
- Operational burden and required expertise.
- Cost drivers, not fabricated price estimates.
- Scaling boundary and likely bottleneck.
- Data consistency and transaction needs.
- Security, tenant isolation and blast radius.
- Deployment independence and failure coupling.
- Vendor lock-in, portability and reversibility.
- Observability, backup and recovery responsibilities.

Recommend one option with rationale and describe conditions that justify alternatives.

### 4. Build the proposed web application model

At the level justified by requirements, define:
- Actors, roles, tenant/workspace boundary and primary journeys.
- Public website vs authenticated application areas.
- Frontend app/route groups, page/layout/feature modules and browser state.
- API boundary (REST, GraphQL, server actions, BFF, etc.) only where chosen/required.
- Domain modules and responsibilities.
- Data entities, ownership, relations and lifecycle.
- Authentication, authorization and enforcement responsibility.
- External providers, webhooks and failure/retry responsibilities.
- Async jobs/events only where there is a real requirement.
- File/media storage and search only where needed.
- Environments, deployment units and operational responsibilities at an appropriate level.

Do not over-specify implementation details that require later discovery. Label all not-yet-built elements as Proposed.

### 5. Typical Greenfield deliverable

A useful first architecture pack might include:
1. Product/system brief and explicit assumptions.
2. System context diagram.
3. Container/runtime diagram.
4. Core user journey sequence (for example sign-up/onboarding or checkout).
5. Proposed data model/ERD.
6. Identity/authorization/trust-boundary view.
7. Deployment direction diagram if hosting/runtime decisions are sufficiently clear.
8. Alternatives/trade-offs and open decision register.
9. Recommended implementation sequence and dependency map.

For a very small static site, use fewer diagrams. For a complex multi-tenant or payment-enabled SaaS, add data, auth, webhook, event and failure views as needed.

Do not treat this list as a mandatory pack. Select each diagram by answering: "Which requirement, user journey, boundary, or engineering decision will this view make easier to understand?" If no clear answer exists, omit it. The same product category can require different diagrams depending on its actual brief.


## B. Feature impact and architecture change

### 1. Establish baseline

Identify current As-Is architecture, relevant code paths, existing design decisions, and exact requested change. Do not assume the feature is approved or already implemented.

### 2. Trace impacted boundaries

Review:
- User journeys and frontend routes/components.
- API routes, contracts, validation and middleware.
- Domain/service modules and data ownership.
- AuthN/AuthZ and tenant/resource checks.
- Database entities, constraints, migrations and data lifecycle.
- External integrations, webhooks, background jobs and events.
- Deployment, monitoring, CI/CD, cost/operational responsibilities.
- Unit, integration, contract and end-to-end test paths.

### 3. Produce a change impact matrix

| Area | Current behavior | Proposed change | Risk/dependency | Evidence / decision |
|---|---|---|---|---|
| User journey | ... | ... | ... | ... |
| Frontend/API | ... | ... | ... | ... |
| Auth/data | ... | ... | ... | ... |
| Integrations/jobs | ... | ... | ... | ... |
| Deployment/operations | ... | ... | ... | ... |
| Tests/release | ... | ... | ... | ... |

### 4. Design transition safely

Show current and target flows separately. Include compatibility, data migration, rollout/coexistence, rollback or forward recovery, feature flags, monitoring, and acceptance tests when relevant. Do not execute these changes under this Skill.

## C. Architecture decisions

For each material recommendation, record:
- Decision ID and question.
- Context and requirements.
- Options considered.
- Recommended option and rationale.
- Trade-offs and risks.
- Assumptions and evidence.
- Reversibility and triggers for reconsideration.
- Owner decision required / approved / rejected / deferred.

Do not mark an option Accepted without owner's approval. Hand off proposed data, security, API, UX, QA, and deployment details to relevant Skills when needed.
