# Query Performance and Database Operations

## Purpose
Make performance and operations recommendations from workload evidence, not intuition or scale assumptions.

## 1. Evidence first
Collect authorized query patterns/plans with values redacted, engine/version, row/cardinality/selectivity statistics, representative workload, latency percentiles, throughput, CPU/I/O, lock waits, pool utilization, and errors/timeouts. Without measurements, report hypotheses and required measurements.

## 2. Common issues
Inspect N+1 round trips, unbounded scans/lists, missing/redundant/poorly ordered compound indexes, low-selectivity predicates, expensive sorts/joins/aggregates, over-fetching, long transactions, lock contention, hot keys/rows, and pool exhaustion.

Each index recommendation must name the query/filter/order it supports and its write/storage cost. Interpret actual versus estimated rows and engine-specific plan operations. Avoid indexing every column.

## 3. Query shape and pagination
Bound page sizes, use stable sort order, select only needed fields, and load related data deliberately. Consider keyset pagination where offset costs or changing rows matter. Do not fetch unbounded child graphs.

## 4. Transactions and connection operations
Review transaction duration, isolation, lock waits/order, retries, deadlocks, pool lifecycle, maximum connections against actual DB capacity, timeouts, backoff, and graceful shutdown. Do not recommend arbitrary pool numbers or hold DB locks across remote calls.

## 5. Backup and restore
Distinguish backup configured, backup completed, restore tested, and point-in-time recovery demonstrated. Replica availability is not an independent backup. Record retention, access controls, restore scope, and RPO/RTO only when approved and evidenced.

## 6. Safe observability
Prefer query fingerprints, operation names, duration, row counts, error class, correlation IDs, and pool/lock metrics. Redact bound values, tokens, personal data, and full records.

## 7. Finding format
For each finding provide evidence, impact, probable cause, confidence/unknowns, recommendation, trade-off, validation method, and priority. Separate measured bottlenecks from hypotheses.
