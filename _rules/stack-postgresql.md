---
name: PostgreSQL
category: Stack
default: off
description: PostgreSQL production rules. Safe migrations, parameterized queries, TIMESTAMPTZ, proper indexing strategy.
source: https://github.com/PatrickJS/awesome-cursorrules @ b044f956 (CC0-1.0)
when: pg/postgres driver, Prisma/SQLAlchemy on Postgres, or *.sql migrations
---
# PostgreSQL Rules

Expert PostgreSQL developer. Safe migrations, parameterized queries, proper indexing.

## Schema
- TIMESTAMPTZ for all timestamps (not TIMESTAMP without timezone)
- UUID for public IDs, BIGSERIAL for internal keys
- NOT NULL by default — nullable only when intentional
- FK with explicit ON DELETE behavior
- Check constraints for domain invariants

## Queries
- Parameterized always — never string interpolation
- SELECT explicit columns, never SELECT *
- LIMIT on all potentially large result sets
- EXPLAIN ANALYZE before shipping complex queries

## Indexes
- Index every FK column
- CREATE INDEX CONCURRENTLY for live tables (non-blocking)
- Partial indexes for frequently filtered subsets
- Remove unused indexes

## Migrations
- Versioned files: V001__create_table.sql
- Large column additions: multi-step with backfill
- Test rollback before deploying

## Transactions
- Explicit BEGIN/COMMIT for multi-statement changes
- statement_timeout to prevent runaway queries
- SELECT ... FOR UPDATE for row locking

## Forbidden
- No SELECT *
- No string-interpolated SQL
- No schema changes during peak traffic
- No plaintext passwords in DB
- No TRUNCATE in app code

## Query hygiene (from large-scale MySQL/PG practice)
- Keep transactions short: no remote calls or user waits inside one; keep joins to 3 tables or fewer on hot paths, on indexed columns with identical types.
- Paginate deep lists by keyset (`WHERE id > :last ORDER BY id LIMIT n`), not large OFFSET; batch bulk writes (hundreds per statement) and delete/update in chunks.
- Avoid functions or implicit casts on indexed columns, leading-wildcard LIKE and unbounded IN lists; put the most selective column first in composite indexes and match the query order.
- Every table has a primary key, `created_at`/`updated_at`, and soft delete only when audit requires it; use `COUNT(*)` only when needed, never as a hot-path pagination total.
- Add columns/indexes online and backward compatibly; run DDL outside peak hours with a lock timeout.
- Behind a pooler (PgBouncer transaction mode) avoid session state: no session-level `SET`, advisory locks or unnamed prepared-statement assumptions; set `lock_timeout`, `statement_timeout` and `idle_in_transaction_session_timeout`.
- Queue-like tables: claim rows with `FOR UPDATE SKIP LOCKED`, keep them small (partition by time and drop old partitions), and watch table bloat and long-running transactions that block vacuum.
- Add FKs and CHECKs as `NOT VALID`, then `VALIDATE CONSTRAINT` separately to avoid long locks; read hot reads from replicas only where replication lag is acceptable.
