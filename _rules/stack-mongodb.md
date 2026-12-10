---
name: MongoDB / Mongoose
category: Stack
default: off
description: Query performance, joins, indexes, pagination and atomic writes for MongoDB backends
when: mongoose or mongodb driver in deps
---
- **Read-only queries use `.lean()`** (POJO, faster, less memory). `aggregate()` already returns POJOs; `.lean()` there is a no-op.
- **No N+1.** A loop with `await query` inside is a bug: batch with `$in` + a `Map` lookup, or one aggregate with `$lookup`. `populate` only for 1-2 top-level fields; lists > 20 items use `$lookup`.
- **`$lookup` defaults to pipeline form** (`let` + `$match: {$expr}` + `$project`): it lets you add filters/projections later without rewriting callers. Always `$project` only needed fields. 1-1 joins: `$unwind` with `preserveNullAndEmptyArrays: true`.
- **Index before data exists:** every filter field, foreign key (`user_id`, `shop_id`...), sort field (compound `{tenant: 1, created_at: -1}`), first `$match` of aggregates. Unique and TTL indexes for constraints/expiry. Adding indexes on big production collections is costly; design them with the model.
- **Compound index order: Equality, Sort, Range (ESR).** Check hot queries with `explain('executionStats')`: no COLLSCAN, keys examined close to returned.
- **Schema anti-patterns:** no unbounded arrays (cap or reference), no huge documents (16 MB hard limit), avoid `skip` on large offsets, avoid many unused indexes (write cost).
- Set `maxTimeMS` on user-facing queries; one shared client per process (pool), never per request.
- **Paginate** with `page`/`limit`, capped `limit`, stable sort, and return `{data, paginate: {page, limit, total_page, total_record}}`. Deep pages on huge collections: cursor/keyset pagination.
- **Write-critical paths** (inventory, payment state, balances, counters) use atomic operators (`$inc`, `findOneAndUpdate` with guards, `bulkWrite`) with `writeConcern: majority`. Never read-modify-save for counters.
- Multi-document updates without transactions follow the `data-integrity` skill (primary-first guarded update, idempotent related updates, async side effects).
- Cache is a service concern, not a repository concern: cache-aside with key convention, invalidate on write + TTL backup; never cache inventory, in-flight orders or per-user sensitive data.
