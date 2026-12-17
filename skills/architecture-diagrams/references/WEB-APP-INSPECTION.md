# Web Application Inspection Playbook

## Purpose

Use this playbook for Existing Project / As-Is Discovery and Architecture Audit. Discover actual relationships and runtime responsibilities; do not infer architecture from folder names or technology popularity.

## 1. Establish scope and project shape

1. Resolve the repository/project root using reliable host context and the actual filesystem.
2. Identify monorepo, multi-app workspace, packages, frontend/backend separation, shared libraries, and deployment units.
3. Record inspected revision/branch/working-tree state when Git is available. If unavailable, say so.
4. Exclude generated output, caches, vendored packages, examples, fixtures, and build artifacts from first-party architecture unless the task concerns them.
5. Record paths inspected and paths that could not be read. Do not claim full coverage from a partial checkout.

## 2. Inspect evidence by layer

| Layer | Useful evidence | Trace questions |
|---|---|---|
| Product boundary | README, product docs, requirements, route definitions | What does the product do? Who are its actors? What is external? |
| Frontend entry | package manifest, framework config, app entry, router | Where does browser execution begin? Which apps/packages are deployed? |
| Pages and routes | route files, page/layout modules, navigation config | Which public/private pages exist? How are nested layouts represented? |
| UI components | page imports, feature folders, state stores, forms | Which components own a journey? Where is state kept? |
| Browser/API boundary | fetch/HTTP clients, generated clients, server actions, BFF | Which UI modules call which API or server action? |
| API entry | server bootstrap, route registration, controllers/handlers | Which requests enter the backend and through which route/method? |
| Middleware and identity | middleware, auth config, session/token code, policies | Where are identity, session, tenant and role checks actually enforced? |
| Domain/application | service/use-case/domain modules | Where are business rules executed? Are they separated from HTTP handlers? |
| Persistence | schema, ORM models, SQL, migrations, repositories | Which stores exist? Who owns each entity? What constraints are defined? |
| Integrations | API client configuration, webhook handlers, SDK use | Which external systems are called or call into the app? |
| Async work | queues, workers, cron/scheduler, event handlers | What triggers work? How are retries/idempotency represented? |
| Delivery/runtime | Docker, IaC, hosting config, CI/CD, environment names | What is configured for build/deployment? What is not proven to be running? |
| Operations | health/readiness, telemetry config, backup/restore scripts | What operational behavior is configured? What remains unknown? |
| Tests | unit/integration/API/E2E tests, mocks, test config | Which architecture paths are tested, and which are only assumed? |

## 3. Trace critical journeys end to end

Select journeys by user impact and architecture risk: sign-in, onboarding, search, create/update/delete, checkout, subscription change, file upload, reporting, webhook processing.

For each journey, attempt to trace:

1. Actor and initiating UI route/page/component.
2. User action and client state/validation.
3. Request boundary: URL/path, method, server action, or event.
4. Authentication and authorization enforcement (identity, tenant, resource ownership, permission).
5. Handler/controller and middleware.
6. Domain/service/use-case logic.
7. Data read/write and transaction boundary.
8. External integration or asynchronous event, if any.
9. Response/error and resulting UI state.
10. Related tests or explicit absence of coverage.

Record every unverified transition as Unknown or Inferred. A route name, import path, or client-side guard alone does not prove server-side authorization.

## 4. Model boundaries correctly

- **Application boundary:** what is built and controlled by the product team.
- **Deployment boundary:** what is independently deployed or operated.
- **Trust boundary:** where data/commands cross a different trust level, identity, network, or ownership domain.
- **Data ownership boundary:** which service/module is authoritative for a record.
- **API boundary:** a contract or interaction between independently meaningful components; do not call every function an API.
- **Runtime boundary:** where processes, containers, serverless functions, workers, browsers, and managed services execute.

A directory, package, class, container, service, and deployment unit are different things. Model the correct level based on evidence.

## 5. Classify project completeness

- **Broad:** key entrypoints, routes, APIs, data/auth and delivery config inspected.
- **Focused:** only specified subsystem/journey inspected.
- **Partial:** important source/config paths missing or inaccessible.
- **Design-only:** no implementation exists or was supplied.

A greenfield project is not an incomplete existing project; it is Design-only. List missing evidence by category.

## 6. Common architecture traps

- A frontend route guard is not server-side authorization.
- A login library does not prove every API is authenticated.
- A database SDK in package.json does not prove it stores production data.
- A Dockerfile does not prove a production container is deployed.
- A hosting config sample does not prove the live topology.
- A webhook URL does not prove signature verification or idempotency.
- A queue dependency does not prove jobs are enqueued or consumed.
- A service folder does not prove domain logic is separated from HTTP handlers.
- A README diagram is a claim to verify, not primary runtime evidence.
- A test mock does not prove a production integration exists.

## 7. Existing architecture inspection report

| Area | Observed paths | Status | Coverage / missing evidence |
|---|---|---|---|
| Frontend and routes | ... | Verified / Partial / Unknown | ... |
| API and server entry | ... | ... | ... |
| Auth and authorization | ... | ... | ... |
| Domain/services | ... | ... | ... |
| Database/storage | ... | ... | ... |
| Integrations and async | ... | ... | ... |
| Deployment/operations | ... | ... | ... |
| Tests | ... | ... | ... |

Then select diagrams that answer the user's question. Do not draw all possible views merely because files exist.
