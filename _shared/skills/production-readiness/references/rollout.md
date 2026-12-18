# Rollout and recovery sequence

## Before changing traffic

1. Record the known-good and candidate artifact digests, configuration, schema versions, supported clients and flag values. Locate the last reversible action. Identify who owns launch, monitoring, incident response, customer support and data recovery.
2. Define the control population, stable cohort key, minimum representative sample, observation interval, stop thresholds and who can halt the rollout. Use the product's measured baseline and objectives. For a first launch without traffic, use acceptance targets, controlled load and a limited pilot. State which assumptions remain unmeasured.
3. Prepare a tested stop or containment action. Depending on the product this may be a feature switch, a traffic shift, a signed repair or pausing a store rollout. Account for clients already upgraded. Check that old clients can still read new data and that stopping a rollout preserves in-flight work.

## Rehearse recovery

For a schema change, expand first, deploy compatible readers and writers, backfill in resumable batches and reconcile before retiring the old representation. Exercise interruption and restart using representative old records. Do not depend on a binary downgrade once data becomes incompatible. Verify a forward repair path before that point.

For persistent data, restore a copy into a separate target with outgoing effects isolated. Check representative reads, constraints, record counts and critical domain totals. Include transactions committed between backup and cutover. Measure elapsed time to a usable service and the gap to the last recovered committed change. Compare with agreed recovery time and recovery point objectives. Test duplicates and backlog processing after restart.

## During an authorized rollout

- Verify the candidate and effective configuration on the first cohort. Compare the same time window and comparable workloads. Watch user completion, errors, latency, saturation and data invariants at each stage. Include delayed effects such as queued jobs.
- Pause progression when telemetry or samples are insufficient. On a stop condition follow the authorized containment procedure, confirm its actual effect and check for lost or repeated writes. Preserve diagnostic evidence.
- After the observation window, verify the intended version distribution, backlog, service objectives, data correctness and support signals. Retire temporary flags only after compatibility and recovery conditions allow it. Capture regressions as new cases.

[Google SRE on canaries](https://sre.google/workbook/canarying-releases/) · [Google SRE on launches](https://sre.google/sre-book/reliable-product-launches/) · [AWS recovery testing](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_backing_up_data_periodic_recovery_testing_data.html)
