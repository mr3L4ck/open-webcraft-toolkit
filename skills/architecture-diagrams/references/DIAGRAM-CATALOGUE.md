# Web Application Diagram Catalogue

## Selection principles

A diagram is a communication tool, not a checklist item. Every diagram must answer one primary question for a named audience. Start with the smallest useful set, split complex views, and explain why important views were omitted.

| Diagram | Primary question | Minimum elements |
|---|---|---|
| System context | Who uses the product and what external systems does it depend on? | Actors, system boundary, external systems, labeled relationships |
| Container / runtime topology | Which applications/processes/stores run and communicate? | Browser/client, app/API, workers, stores, integrations, protocols when known |
| Website sitemap / route hierarchy | What pages and navigation areas exist? | Routes, parent/child structure, public/private or role area only when evidenced |
| Frontend module/component map | How is the browser application divided? | Page/layout/feature modules, shared components, state and API boundaries |
| Backend component/layer map | Where does request handling end and domain/data work happen? | Routes/handlers, middleware, domain/services, repositories/adapters, stores |
| API interaction map | Which callers depend on which API contracts? | Caller/callee, direction, path/method if verified, auth/error boundary |
| Sequence diagram | What happens during one important journey? | Actor, UI, request, auth/validation, domain, data/integration, response and relevant failure |
| ERD / data model | What records exist and how are they related? | Entities, keys, cardinality, optionality, ownership; constraints when evidenced |
| Data flow / lineage | Where does important data originate, move, transform, and persist? | Sources, processes, stores, sinks, trust crossings |
| AuthN/AuthZ map | Who is authenticated and where is each permission enforced? | Identity/session, actors/roles, resources/actions, server-side enforcement |
| Trust-boundary / threat model | Where can trust change or sensitive data cross a boundary? | Trust zones, entry points, assets, external boundaries, control points |
| Deployment topology | What is configured to run in each environment? | Ingress, applications, stores, networks, managed services, environment labels |
| Async/event flow | What triggers background or event-driven work? | Producer, event, broker if present, consumer, retry/idempotency if evidenced |
| State machine | Which states and transitions govern a business object? | States, triggers, guards, transitions, terminal and recovery states |
| Failure/recovery flow | What happens when an important dependency or step fails? | Failure point, timeout/retry/fallback/compensation/manual recovery |
| CI/CD flow | How does source become a deployed release? | Trigger, build, tests, artifact, approval, environment promotion, rollback |

## Recommended diagram sets

### Small marketing/content website

Usually a sitemap, page/template component map, and simple deployment view if hosting is known. Do not add a database/backend architecture if the site is static and none exists.

### SaaS / authenticated web application

Usually system context, container/runtime view, frontend route/module map, critical user sequences, ERD/data ownership, auth/trust-boundary map, and deployment view only to the level supported by evidence.

### E-commerce / marketplace

Consider buyer/seller/admin context, catalogue/order/payment data model, checkout sequence, payment provider webhook/state lifecycle, seller/tenant authorization, notifications/async flow if implemented or required, and deployment/operations view.

### API-first platform

Consider system context, API/service interaction map, backend components, auth/resource boundary, ERD/data flow, async events where relevant, and deployment topology.

### Existing complex monorepo

Start with workspace/application inventory and container boundaries. Then create per-app component maps and cross-app integration views. Do not produce one oversized diagram of every file/package.

## C4-inspired decomposition

1. **System context:** people and external systems around the product.
2. **Container/runtime:** applications, processes, stores, and communication.
3. **Component:** major modules inside one application/container.
4. **Code/detail:** only when a concrete implementation question requires it.

Do not imply that a folder or class is a separately deployed container.

## As-Is, To-Be, and Transition

- **As-Is:** directly evidenced implemented architecture.
- **To-Be:** proposed target; every unimplemented node/edge must be visibly marked Proposed.
- **Transition:** explicit steps between current and target states, including coexistence/migration boundaries.
- **Audit overlay:** show current/stale/contradicted claims in a register; do not silently edit accepted design.

## Readability and scope

- Prefer one question and one audience per diagram.
- Keep labels short and relationships directional.
- Group related modules into meaningful boundaries.
- Split by bounded context, actor journey, or environment when edges overlap excessively.
- Use stable IDs in the index (for example AD-01) and descriptive filenames.
- Provide a text summary for readers who cannot render Mermaid.
- Never rely on color alone to distinguish trust or evidence status; include text labels and a legend.
