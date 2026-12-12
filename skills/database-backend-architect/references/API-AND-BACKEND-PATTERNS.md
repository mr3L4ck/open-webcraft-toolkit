# API and Backend Design Patterns

## Purpose
Define backend operations around validation, authorization, transactions, retries, and stable contracts.

## 1. Request path
Trace transport/handler → identity → authorization → validation → domain/application operation → repository/transaction → external side effect → response. Keep handlers thin; enforce invariants for API, job, webhook, and internal entry points.

## 2. Operation contract
For each operation record method/route/message, actor and tenant/resource scope, inputs/bounds/normalization, authorization predicate, state transition, transaction, external side effects, success response, stable error categories, pagination/filter/sort, idempotency/retry, audit, and tests. Map accepted fields explicitly to prevent mass assignment. Apply allow-lists and resource/page limits.

## 3. Errors and compatibility
Use stable categories for invalid input, unauthenticated, unauthorized, missing resource, conflict/state mismatch, rate limit, and temporary dependency failure. Avoid leaking stack traces, SQL, schema names, connection details, or secrets. Prefer compatible additive fields; document deprecation/versioning when necessary.

## 4. Pagination
Use deterministic ordering with a unique tie-breaker and bounded page size. Offset pagination can fit small/static datasets; cursor/keyset often suits large/changing data. Validate fields and filters against allow-lists. State consistency limitations across pages; do not promise snapshot semantics without implementation evidence.

## 5. Idempotency and external effects
For retryable operations define key scope, retention, payload fingerprint, lifecycle, conflict behavior, and atomic persistence with the business result. For webhooks/jobs store event identity under a uniqueness rule, authenticate the sender, make processing replay-safe, and define retry/backoff/dead-letter/manual replay/reconciliation. Consider transactional outbox/inbox when DB commit and publish must be coordinated. Assume duplicate delivery unless provider guarantees and end-to-end handling prove otherwise. Do not claim exactly-once casually.

## 6. Transactions and consistency
Identify the invariant and smallest atomic unit. Consider isolation, optimistic versioning, row/advisory locks, lock order, timeouts, deadlock/serialization handling, and safe retries. Avoid network calls under DB locks. Cross-service workflows need explicit eventual consistency and compensation/reconciliation, not a fictitious cross-provider ACID transaction.

## 7. Backend security
Use parameterized queries, allow-listed input mapping, server-side authorization, request/page/resource limits, safe parsing, approved secret configuration, and minimized audit events. Return generic internal errors with correlation IDs rather than DB details.

## 8. Review questions
Does each operation define caller, ownership, validation, authorization, invariant, transaction, stable errors, pagination, retries/idempotency, and tests? Are the same rules enforced for jobs and webhooks?
