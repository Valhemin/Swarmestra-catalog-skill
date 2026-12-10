---
name: production-readiness
description: Enforce Production Readiness Review (PRR) across contracts, observability, security, resilience, and rollback before shipping.
---

# Production Readiness Review (PRR)

Never ship code, infrastructure, or automated workflows to production without proving they survive real traffic, partial failures, and rapid rollback.

## 1. PRR Scorecard (Check Every Item)
1. **Contracts & Compatibility**:
   - Rolling-deploy safe: old code + new schema and new code + old schema both work.
   - State-changing endpoints, webhooks, and jobs are **idempotent** (idempotency keys / upserts).
   - Risky features sit behind a **feature flag or kill switch**.
2. **Database & State Migrations**:
   - Destructive changes use **expand-and-contract** (add nullable -> backfill -> switch reads/writes -> drop old).
   - No long-running table locks on hot production tables.
3. **Observability & Runbooks**:
   - **Structured logs** include `request_id`/`trace_id`; **zero** secrets, tokens, or raw PII logged.
   - **RED/USE metrics** (Rate, Errors, Duration / Utilization, Saturation, Errors) and OTel spans cover critical paths.
   - Alerts map to user-facing SLO burn and link to an actionable **runbook** (triage + mitigation steps).
4. **Security & Abuse Protection**:
   - Least-privilege IAM/API scopes; secrets injected via runtime env/secret manager, never committed.
   - All external inputs validated at trust boundaries; rate limits and payload size caps enforced.
5. **Resilience & Rollback**:
   - Explicit **connect + read timeouts** on every HTTP, DB, and subprocess call; bounded retries with exponential backoff + jitter; circuit breakers/fallbacks for non-critical deps.
   - **Tested rollback path**: exact command/toggle to revert within minutes if canary metrics degrade.

## 2. Go / No-Go Release Gate Output
```markdown
## Production Readiness: GO | NO-GO
- **Contracts & Migrations**: PASS/FAIL (<notes>)
- **Observability & Alerts**: PASS/FAIL (<notes>)
- **Security & Limits**: PASS/FAIL (<notes>)
- **Timeouts & Rollback**: PASS/FAIL (<exact revert command/flag>)
- **Blocking Items**: <list or "None">
```

## 4. SRE practice (Yandex SRE handbook, public postmortems)
- Define SLIs from the user's view (successful requests, latency under a threshold) with an error budget; when the budget is spent, freeze risky releases until it recovers.
- Postmortems are blameless and end in owned, dated action items; classify each as detect / mitigate / prevent and track them to closure. Mitigate first (rollback, switch, drain a zone), diagnose after.
- Keep capacity headroom to survive the loss of one availability zone; verify with a drill, not a spreadsheet.

## 3. Related
Dependency fallbacks, rollout rings and capacity proof: see `degradation-and-gray-release`. Caches and locks: `cache-consistency`.
