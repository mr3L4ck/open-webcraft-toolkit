# Data Model and Storage Design

## Purpose
Turn product behavior and access patterns into an explicit data model. Model ownership, invariants, lifecycle, consistency, and query needs—not only tables.

## 1. Domain model
For every entity/aggregate record business meaning, stable identity, authoritative owner, tenant/workspace, relationships/cardinality, state transitions, concurrent invariants, sensitivity/retention, and read/write access patterns. Do not derive a schema only from screen fields.

## 2. Relational design
Review primary/natural keys, foreign keys, tenant-scoped uniqueness, check constraints, nullability/defaults, referential delete behavior, indexes, precision, and time-zone semantics. Use exact decimal/numeric values for money; state currency and rounding rules. Derive indexes from predicates, joins, ordering, cardinality, and selectivity; disclose write/storage cost. Define whether deletion is restrict, cascade, set-null, archive, or explicit lifecycle handling. Normalize to prevent conflicting copies; denormalize only with a source-of-truth and reconciliation strategy.

## 3. Document and key-value design
For documents, define aggregate boundary, maximum growth assumptions, embed/reference rationale, atomic update boundary, duplicated data source of truth, contention, query indexes, and reconciliation. For key-value stores, define partition/key design, hot-key risks, TTL, conditional writes, and recovery/export. A cache is not authoritative persistence unless explicitly designed as such.

## 4. Tenancy and ownership
For shared relational tables, prevent cross-tenant references with composite foreign keys and composite ownership constraints. Keep tenant-root identity separate from child scoping: a workspace-root slug is globally unique (or unique in its parent organization), whereas a project slug may be unique per workspace with `UNIQUE (workspace_id, slug)`. Never model a workspace root as belonging to itself through a synthetic `workspace_id` just to scope its slug. If a child stores both `workspace_id` and `parent_id`, define a parent key such as `UNIQUE (workspace_id, id)` and a composite FK `(workspace_id, parent_id) REFERENCES parent(workspace_id, id)`. Independent FKs on `parent_id` and `workspace_id` do not enforce that they belong together. For association tables, add composite FKs to both the parent resource and the tenant-scoped membership so the linked user and resource share the same tenant. Apply the same rule to invoices/subscriptions, project memberships, and other tenant-owned relationships; alternatively omit a redundant tenant key and derive ownership through a single constrained parent relation. For document stores, encode and validate the equivalent tenant ownership invariant at the aggregate boundary. Database-per-tenant or schema-per-tenant designs add provisioning, migration fan-out, connection, backup, and tenant-move complexity. Compare isolation and operational cost; no model is universally safest. A global record referenced by tenants needs explicit sharing/ownership rules.

## 5. Lifecycle and integrity
Define who may create/read/update/archive/restore/delete, which fields are immutable, which changes require audit, how child records/exports/events are handled, and retention/anonymization/legal-hold decisions. Put invariants in DB constraints when they must hold regardless of entry point; keep multi-step workflows in domain logic and transactions.

## 6. Review checklist
- Every entity has meaning, owner, and tenant scope.
- Each relation has cardinality and delete behavior.
- Unique/check constraints encode actual business rules.
- Money, time, and status semantics are explicit.
- Indexes match real access patterns and state their trade-offs.
- Document duplication has a source of truth and reconciliation.
- Retention and deletion are scoped, approved, and testable.
- Invariants survive concurrent writes and alternate entry points.

Use templates/DATA-MODEL-SPEC.md. Keep unresolved domain rules as questions, not accepted decisions.
