# Operate a measurable release

## Build a small dashboard from actual journeys

Use the existing monitoring system and check its data source, environment and freshness. Add a release marker with build, configuration and rollout cohort. Limit access to approved roles. Keep restricted diagnostics separate from the customer view.

- **Owner view.** Show eligible attempts, unique confirmed outcomes, completion rate, cancellations, reversals and unresolved transactions. For funnels display step counts, drop-off, period, time zone and completeness. Compare equivalent cohorts. Show the last successful refresh and flag partial windows.
- **Service view.** Show request or job volume, error and timeout rates, latency distributions for successes and failures, saturation and dependency health. Include queue depth, oldest job and dead letters where applicable. A worker needs completion freshness even if HTTP health is green. A mobile or desktop release needs crash-free sessions, startup failures and update outcomes by supported version. For AI features check task completion, fallback, cost per successful task and tool errors using safe aggregate labels.
- **Collection view.** Monitor ingestion delay, exporter failures, queue saturation, dropped records, unexpected schema versions, duplicate rate and mismatch against eligible source totals. A silent collector can resemble a quiet business. Use an independent heartbeat or permitted synthetic probe. Test stale data and empty-series handling.
- **Diagnosis.** Start from a user symptom and release marker. Correlate structured logs and sampled traces with an opaque correlation ID across trusted services and jobs. Use bounded metric dimensions such as route template, operation, status class and platform. Keep individual identifiers, raw paths and exception text out of labels. Budget trace sampling, metric series and log storage. Protect the integrity and retention of required security records independently of sampling.

## Define and exercise an alert

For each critical journey agree a service level indicator, objective, time window, minimum evidence and recovery action. Derive limits from commitments and measured behavior. Example only — 9,970 good out of 10,000 eligible booking attempts is 99.7%. If the agreed objective is 99.9% over that same period, the failure allowance is 10 and 30 failures consume three times the allowance. Define a good attempt by correct durable outcome and response deadline. Count timeouts at the entry boundary, including requests that never reached the app. Track business rejections separately under an explicit policy.

Use short and long windows together to detect rapid and sustained budget consumption. For low traffic, combine synthetic journeys, task deadlines and raw failure counts. Treat an empty denominator as unknown. Immediately investigate critical invariants such as a duplicate charge or cross-account disclosure even at low volume. Route urgent, actionable impact to the authorized responder and slower drift to planned investigation.

1. In a controlled environment run a valid synthetic journey. Follow a known signal through ingestion to the correct dashboard. Confirm the test cohort is excluded from business metrics.
2. Simulate a dependency timeout or a failed worker. Confirm detection within the stated interval and only the intended test destination. Verify alert content, build, affected operation, runbook, acknowledgment, escalation, duplicate suppression and recovery notification. Keep real paging within authorized scope.
3. Interrupt the optional exporter. Check latency and success of the product operation, queue limits, discard policy, loss signal and recovery after reconnect. Exercise a stale dashboard and expired credentials. For mandatory audit capture, verify the project's policy for an unavailable sink.
4. Before increasing traffic, compare the candidate and control using comparable windows. Check missing signals, regressions, backlog, cost and records written during the rollout. On a stop condition follow the approved containment procedure. Reconcile any writes before resuming. Verify the user journey and watch for delayed effects.

For a solo operator, identify who receives a warning, how they reach the affected release, which safe switch or recovery path they have and how they confirm recovery. Use a tested contact route with a clear fallback. Label an unobserved interval and assign the next check when ongoing access is unavailable.

[Google SRE monitoring](https://sre.google/sre-book/monitoring-distributed-systems/) · [Alerting on SLOs](https://sre.google/workbook/alerting-on-slos/) · [OpenTelemetry resilience](https://opentelemetry.io/docs/collector/resiliency/) · [Prometheus labels](https://prometheus.io/docs/practices/naming/)
