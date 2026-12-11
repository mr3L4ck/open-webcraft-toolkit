# Database Migration and Recovery Plan

## Change summary
- Owner/approver:
- Environment:
- Database engine/version:
- Application revision(s):
- Migration tool/revision:
- Change classification:
- Affected entities/tables/collections:
- Data sensitivity:
- Explicit authorization scope:

## Preflight
| Check | Evidence/command | Expected | Actual | Stop condition |
|---|---|---|---|---|
| Schema drift | | | | |
| Duplicate/null/invalid data | | | | |
| Dependency inventory | | | | |
| Backup completion | | | | |
| Restore rehearsal | | | | |
| Lock/downtime assessment | | | | |
| Staging rehearsal | | | | |

## Expand/migrate/contract
| Step | Schema/code change | Compatible app versions | Batch/checkpoint | Validation | Owner |
|---|---|---|---|---|---|

## Backfill safety
- Idempotency/checkpoint:
- Batch/rate control:
- Concurrent-write handling:
- Retry/restart behavior:
- Progress/failure metrics:
- Reconciliation query:

## Rollback and forward recovery
- Code rollback:
- Schema rollback feasibility:
- Data-loss/conversion risk:
- Forward-fix option:
- Backup/PITR restore:
- Point after which rollback is unsafe:
- Recovery decision owner:

## Rollout and final approval
Record lock/replication/pool signals, application errors, integrity checks, stop criteria, communication, and post-change observation. Production writes require separate explicit owner authorization; this plan alone is not approval.
