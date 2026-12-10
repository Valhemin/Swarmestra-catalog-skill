---
name: degradation-and-gray-release
description: Circuit breaking, graceful degradation, rate limiting, gray (canary) release and full-link load testing for services that must stay up under failure and change.
---

# Degradation, gray release and capacity proof

Use when designing a dependency call, a risky rollout, or preparing for a traffic peak. Complements `production-readiness`.

## Protect callers from slow or failing dependencies
- Classify dependencies as strong (request cannot succeed without it) or weak (optional enrichment, recommendations, counters). Weak dependencies must have a fallback; only strong ones may fail the request.
- Circuit breaker per dependency: open on error-rate or slow-call-rate over a sliding window with a minimum call count; half-open after a wait with a limited number of probe calls; it closes if the probes' failure/slow-call rate stays below the thresholds, otherwise it reopens (Resilience4j semantics; tune the window and minimum calls per dependency, as defaults are generic). Log and expose every state change.
- Bulkhead: separate thread/connection pools or concurrency limits per dependency so one slow callee cannot exhaust the shared pool.
- Timeouts must shrink down the call chain (callee timeout < caller timeout); retry only idempotent calls, at one layer only, with a retry budget, to avoid retry storms.
- Rate limit at the edge and per tenant/user; shed load by priority (keep checkout and payment, drop recommendations and exports) rather than failing everything.

## Degradation switches
- Every degradation has a named switch (config, no deploy), a defined fallback (cached, default, static, or "try later"), and an owner. Ordering: disable non-core features first, then serve stale data, then reject lowest-priority traffic.
- Switches must be rehearsed. An untested fallback is a second outage. Alert when a switch flips, and log which responses were degraded.
- Never degrade silently on money, stock or permission paths: fail the operation explicitly instead of returning a guessed value.

## Gray (canary) release
- Roll out in rings: internal/test accounts -> 1% -> 5% -> 25% -> 100%, split by user/tenant id hash (sticky) rather than random per request, and keep one region or cell as the first ring.
- Define promote/abort criteria before starting: error rate, p99 latency, business metrics (orders, payment success) versus the control group, and a minimum observation time per ring. Breach = automatic rollback, not a meeting.
- Schema and message changes go first and stay backward compatible (expand-and-contract); code with a new contract ships later behind a flag.
- Keep the old version runnable until the final ring has soaked; rollback is a flag flip or traffic shift, not a rebuild.

## Full-link load testing
- Test in production-like capacity with production-shaped traffic (replayed or synthesized mix, realistic data skew and hot keys), not a single endpoint in isolation.
- Mark test traffic (header propagated through every service and queue) and route its writes to shadow tables/topics so real data and downstream partners are untouched; notifications and payments are stubbed.
- Ramp until saturation to find the bottleneck and the knee, then verify the limits, breakers and degradation switches actually trigger; record capacity per service and the headroom you need for the peak.
- Re-run before big events and after architecture changes; fail the gate if p99 or error budget is breached at the target load.
- Load profile: model open-model (fixed arrival rate) load rather than closed-loop virtual users, so a slow service shows queueing instead of silently reducing the offered load (fixed-RPS schedules, as in Yandex.Tank or k6 arrival-rate executors); compare percentiles and the error ratio per step, not averages.
- Feature-flag hygiene: each flag has an owner, an expiry date and a removal ticket; test both states in CI; a flag that has been 100% for a full soak period is deleted, not kept as a permanent branch.
