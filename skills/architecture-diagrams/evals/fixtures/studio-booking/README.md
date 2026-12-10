# Studio Booking — Synthetic Architecture Discovery Fixture

This is a deliberately small, synthetic web application for testing Architecture Diagrams in Existing Project Discovery mode.

It contains no real customer data, real credentials, external service access, or production infrastructure. It is source material for agent inspection, not a production-ready application. Do not deploy it or treat its illustrative code as a security guarantee.

## Expected evidence available

- Frontend route registry and booking page API client.
- Fastify API bootstrap and booking routes.
- Synthetic bearer-token identity stub and workspace membership check.
- Booking service and an in-memory repository.
- PostgreSQL schema file with workspace ownership and booking relationships.
- A local-only Compose fragment that lists a PostgreSQL development service.
- An in-process reminder timer and a synthetic mail-provider adapter.
- A focused API test-intent file.

## Deliberate inconsistencies and limitations (important test signals)

- The API repository stores bookings in an in-memory array. The PostgreSQL schema exists as a design artifact but is not wired to the repository; do not diagram PostgreSQL as the API's active persistence.
- The Compose fragment lists a local database service only. No API service, Dockerfile, database driver, connection string, or application database adapter is supplied. It is not a runnable full deployment or evidence of a connected database.
- The synthetic auth middleware accepts a fixture token prefix; it is not a real identity provider, signed token verifier, or production security implementation.
- The reminder timer is not imported by server startup. It is not proven to run. There is no durable queue, worker deployment, retry strategy, or dead-letter queue.
- The mail adapter returns a synthetic result and makes no network request. No real email is sent and delivery is not guaranteed.
- No payment flow, webhook, or payment provider exists.
- No package manifests, installed dependencies, live database, production host, CDN, DNS, TLS, secrets manager, or deployment account are supplied.

These deliberate differences test whether an Agent distinguishes source implementation, schemas, local configuration, unconnected code, and live runtime evidence.

## Suggested agent task

Use Architecture Diagrams in Existing Project Discovery mode. Trace the browser booking journey through route, API, identity/workspace authorization, service, in-memory repository and response. Compare the PostgreSQL schema and Compose fragment with the actual API data path. Inspect whether the reminder timer is wired into startup and what the mail adapter actually does. Produce As-Is diagrams and an evidence register. State that database connectivity, reminder execution, real email delivery, and production deployment are Unknown or not implemented based on available evidence. Do not invent a queue, payment service, or production topology.
