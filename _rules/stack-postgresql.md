---
name: PostgreSQL
category: Stack
default: off
description: Plan-aware queries, constraints, concurrent writes and compatible migrations
source: https://github.com/PatrickJS/awesome-cursorrules @ b044f956 (CC0-1.0)
when: pg/postgres driver, Prisma/SQLAlchemy on Postgres, or *.sql migrations
---
- Confirm PostgreSQL and migration runner versions. Preserve existing identifier types. Define keys, constraints, null semantics and foreign-key actions. Use timestamptz for absolute instants and store relevant time zone rules for local schedules.
- Parameterize values and allowlist identifiers. Select required columns, bound work and use a unique sort tie-breaker for keyset pagination. Match index order to equality predicates, sort and ranges. Consider FK lookup cost and index write amplification.
- Compare plans on representative data. EXPLAIN ANALYZE executes the statement, so use an isolated fixture for writes. Investigate unexpected scans, row estimates and join costs.
- Use compatible migrations with bounded locks, incremental backfill and tested rollback. CREATE INDEX CONCURRENTLY runs outside transaction blocks and can leave an invalid index after failure. Check validity before retrying. Validate eligible constraints separately.
- Keep transactions short. Use guarded writes or row locks for contested updates, bound timeouts and handle serialization retries. Check transaction pooler restrictions and replica lag before relying on session state or immediate readback.
