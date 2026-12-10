# Studio Booking — Synthetic Architecture Discovery Fixture

This is a deliberately small, synthetic web application for testing Architecture Diagrams in Existing Project Discovery mode.

It contains no real customer data, credentials, external service access, or production infrastructure. It is source material for agent inspection, not a production-ready application. Do not deploy it or treat its illustrative code as a security guarantee.

## Expected evidence available

- Frontend route and booking page that calls the API.
- Fastify API bootstrap and booking routes.
- Bearer-token identity middleware and workspace membership check.
- Booking service and repository boundary.
- PostgreSQL schema with workspace ownership.
- A scheduled reminder task and a mail-provider adapter.
- Docker Compose for local-only development.
- A focused API test file.

## Deliberate limitations

- Authentication uses a synthetic token lookup stub. It is not a real identity provider.
- No live database, queue, production host, CDN, DNS, TLS, secrets manager, or deployment account is supplied.
- The reminder scheduler is an in-process timer, not a distributed queue.
- No payment flow, webhook, or payment provider exists.
- The fixture does not include package manifests or real dependencies; inspect the source as a static architecture exercise.

## Suggested agent task

Use Architecture Diagrams in Existing Project Discovery mode. Trace the browser booking journey through route, API, identity/workspace authorization, service, repository, PostgreSQL schema and response. Diagram the reminder scheduler only as an in-process scheduled task. Produce an As-Is context/container or component view, a booking sequence, a compact ERD, a trust-boundary view, and an evidence register. State that production deployment and live runtime behavior are Unknown. Do not invent a queue, payment service, or production topology.
