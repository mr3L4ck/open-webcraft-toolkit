# Database Migration and Recovery Playbook

## Purpose
Plan schema/data evolution so old and new application versions can coexist and failure recovery is deliberate.

## 1. Classify the change
Identify additive schema, backfill, behavior/read-write switch, destructive/contract change, or operational change. Inventory all readers/writers: API, jobs, exports, analytics, admin tools, and external consumers.

## 2. Preflight
Record engine/version, migration tool/lock strategy, schema drift, dependency inventory, row/null/duplicate checks, table/index size where known, lock and downtime risk, disk/WAL/replication/pool impact, verified backup and restore procedure, owner/maintenance window, stop conditions, and staging rehearsal. Unknown sizes remain Unknown.

## 3. Expand-migrate-contract
1. Expand with backward-compatible structures.
2. Deploy application code that tolerates old and new forms.
3. Backfill in bounded, restartable, idempotent batches with checkpoints, rate control, and progress/failure metrics.
4. Validate counts, nulls, uniqueness, references, data equivalence, and app behavior.
5. Switch reads/writes deliberately.
6. Observe through a defined recovery window and confirm old consumers are gone.
7. Contract old structures only with explicit approval.

Not every change needs every step; explain why a step is unnecessary.

## 4. Backfill safety
Make jobs idempotent, bounded by stable key/time windows, restartable, rate-limited, and observable. Account for concurrent application writes through dual-write, change capture, version checks, or reconciliation as appropriate. Never put real customer records in fixtures/logs.

## 5. Rollback versus forward recovery
Distinguish code rollback with expanded schema; schema rollback before incompatible data is written; forward fix when data cannot be losslessly converted; and backup/PITR restore with its data-loss window and coordination with writes. A down migration is not automatically safe after new-format data exists.

## 6. Concurrency and stop conditions
Check DDL locks, transaction duration, online index support, table rewrites, replication, deadlocks, and application connection behavior using engine/version-specific evidence. Stop before writes when authority, restore proof, schema drift, compatibility, batch restartability, or material downtime risk is unresolved.

Use templates/MIGRATION-PLAN.md. A completed plan is not authorization to execute it.
