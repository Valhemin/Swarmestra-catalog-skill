---
name: cache-consistency
description: Design cache reads and invalidation for stale data, concurrent misses, expiry spikes or delayed writes.
---

# Cache consistency and hot-key writes

Use when adding a cache, a lock, or a counter/inventory path that must survive traffic spikes.

## Consistency
- Default is cache-aside: read cache, miss -> load DB -> set with TTL. On write: update DB first, then DELETE the key (do not update it in place; concurrent writers leave stale values).
- Reproduce a stale refill with barriers. Pause a reader holding v1, commit v2, invalidate, then release the v1 reader. For a strict no-regression contract, atomically compare a retained version watermark on refill or bypass the cache. Deleting the only version marker loses the protection. A timed second delete and TTL only limit exposure under timing assumptions.
- Simulate cache loss during a read and after a committed write. Bound fallback concurrency, record missed invalidations for replay and verify recovery against the source of truth.
- Pick the staleness budget per data type and write it down; money, stock and permissions need stronger paths than profile or counters.
- Never cache the result of a failed or partial load; never cache per-user data under a shared key.

## Failure modes
- Penetration (keys that do not exist): cache a short-lived null marker and/or a Bloom filter in front; validate ids at the edge.
- Breakdown (one hot key expires): single-flight rebuild per key (mutex or `SETNX` with short TTL), serve the stale value while one worker refreshes, or logical expiry for hot keys.
- Avalanche (many keys expire together): TTL = base + random jitter; warm up before launch; multi-level cache; fall back to a degraded response (see `degradation-and-gray-release`).
- Big keys (huge values/collections) and hot keys: split or shard by suffix, add a local in-process cache with short TTL; delete large keys incrementally, never in one blocking call.

## Distributed locks
- Prefer avoiding the lock: unique constraint, guarded update (`data-integrity`) or a queue per key.
- If a lock is required: unique owner token, TTL longer than the worst critical section, release only if the token matches (atomic script), and a fencing token (monotonic version) checked by the resource, because TTL expiry, GC pauses or a failover to an asynchronously replicated Redis replica can let two holders overlap (Redis docs and Kleppmann's critique of Redlock; Redis TTLs also use the wall clock). If an occasional double holder is unacceptable, rely on the resource's own check, not the lock alone.
- Lock failure must fail closed (reject or retry later), never proceed unlocked. Use the same lock key granularity as the invariant, no coarser.

## Hot inventory / flash sale (seckill)
- Shed load early, in layers: CDN/static page, request rate limit and per-user dedupe, a queue or token gate admitting only about as many requests as there is stock, then the DB.
- Deduct stock atomically in Redis (Lua script / `DECR` with floor check), create the order asynchronously, and make the DB deduction a guarded update (`stock >= n`). Never read-modify-write.
- Hot single-row contention: split stock into N buckets, or queue writes per SKU. Oversell is worse than a sold-out message: reconcile Redis vs DB counts and release held stock on payment timeout.
- Enforce one purchase per user with a unique key; make order creation idempotent so retries and double clicks are harmless.

## Checklist
- [ ] TTL + jitter on every key; null-cache or Bloom for unknown ids?
- [ ] Hot-key rebuild single-flight?
- [ ] Invalidation path covers every writer (including admin and batch jobs)?
- [ ] Locks carry owner token, TTL and fencing, and fail closed?
- [ ] Stock deduction atomic, order creation idempotent, reconcile job exists?
