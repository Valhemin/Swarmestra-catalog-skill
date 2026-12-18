---
name: degradation-and-gray-release
description: Plan a canary rollout, failure isolation, rate limits or graceful degradation when a downstream service becomes unreliable.
---

# Degradation, gray release and capacity proof

Name the critical journey, tolerated loss, cohort key and observation window. In a controlled environment stall one dependency and compare the same cohort with a healthy control. Measure queue growth, latency, errors and correctness. Rehearse rollback, including records written by the candidate version, and verify that recovery drains the backlog.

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
- Select persistent cohorts using a stable user or tenant key. Size each ring for sufficient samples and the agreed blast radius.
- Define promotion and abort thresholds against control before rollout. Include error rate, tail latency, business success, data correctness, minimum sample size and observation window. Hold when telemetry is missing. Follow the authorized rollback procedure if thresholds are breached.
- Schema and message changes go first and stay backward compatible (expand-and-contract); code with a new contract ships later behind a flag.
- Keep the old version runnable while data is compatible. Rehearse a flag change or traffic shift and reconcile writes. Before an irreversible migration, verify forward repair and data recovery. A traffic switch alone cannot reverse data changes.

## End-to-end load testing
- Use synthetic or approved sanitized workloads matching real traffic mix, data skew and hot keys. Isolate all test credentials and storage. A traffic label alone cannot guarantee isolation.
- Mark test traffic (header propagated through every service and queue) and route its writes to shadow tables/topics so real data and downstream partners are untouched; notifications and payments are stubbed.
- Use an approved isolated target and agreed load ceiling, stop conditions and recovery owner. Increase load in bounded steps and stop at the first limit. Record observed bottlenecks and headroom. Exercise fallback controls without disrupting users.
- Re-run before big events and after architecture changes; fail the gate if p99 or error budget is breached at the target load.
- Load profile: model open-model (fixed arrival rate) load rather than closed-loop virtual users, so a slow service shows queueing instead of silently reducing the offered load (fixed-RPS schedules, as in Yandex.Tank or k6 arrival-rate executors); compare percentiles and the error ratio per step, not averages.
- Feature-flag hygiene: each flag has an owner, an expiry date and a removal ticket; test both states in CI; retire temporary rollout flags after the observation period and compatibility checks, retaining separately owned emergency controls.
