---
name: production-readiness
description: Enforce Production Readiness Review (PRR) across contracts, observability, security, resilience, and rollback before shipping.
---

# Production Readiness Review (PRR)

Never ship code, infrastructure, or workflows to production without verifying they can survive real traffic, partial failures, and fast rollbacks.

## 1. Correctness & Contracts
- **Backward compatibility**: Ensure APIs, schemas, and queues support rolling deploys (old readers/writers with new schema).
- **Idempotency & Safe Retries**: Make state-changing endpoints, webhooks, and background jobs idempotent; bound retry loops with exponential backoff and jitter.
- **Feature Flags & Kill Switches**: Gate risky changes behind flags or config toggles so behavior can be disabled without a full redeploy.
- **Graceful Degradation**: Define explicit fallback behavior when non-critical dependencies are slow or unavailable.

## 2. Observability & Runbooks
- **Structured Logging**: Emit structured logs with correlation/request IDs; **never** log secrets, tokens, passwords, or raw PII.
- **Metrics & Tracing**: Instrument RED metrics (Rate, Errors, Duration) and OpenTelemetry spans on critical paths.
- **Actionable Alerts**: Tie alerts to SLO burn or user-facing impact, with a concise runbook link explaining triage and mitigation.

## 3. Security & Compliance
- **Least Privilege**: Scope IAM roles, API tokens, and DB permissions to the minimum required.
- **Trust Boundaries**: Validate and sanitize all external inputs, enforce authz checks, and apply rate limits on public/expensive endpoints.
- **Supply Chain**: Verify lockfiles and run dependency/vulnerability checks before release.

## 4. Resilience & Rollback
- **Explicit Timeouts & Circuit Breakers**: Set connect/read timeouts on every network, DB, and subprocess call.
- **Safe Migrations**: Split destructive schema changes into expand-and-contract steps; never lock hot tables in production.
- **Tested Rollback Path**: Confirm how to revert code, config, or migrations within minutes if post-deploy checks fail.

## 5. Release Gate
- Confirm CI (tests, type-check, lint, build) passes after the final edit.
- Run staging/canary smoke tests on critical user flows and monitor error rates immediately after rollout.
