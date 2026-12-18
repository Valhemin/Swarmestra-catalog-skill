---
name: production-readiness
description: Prepare a production deployment or decide if an app is ready to launch. Verify build identity, configuration, data, access, cost, monitoring, staged rollout and recovery.
---
# Verify that a candidate can operate safely

Identify the revision, artifact digest, platform, channel, target configuration, deployment topology, feature flags, supported upgrades and release owner. Obtain the agreed critical journeys, service objectives, data recovery objectives and release policy. For a QA summary reconcile planned cases against actual runs. For an operational decision use the checks below.

For first launch, a deployment request or a changed environment, use the [deployment checks](references/deployment.md). Derive scope from the project's actual dependencies and distribution channel. Verify production settings and authority before changing traffic.

## Gather candidate evidence

Use evidence from the specific build and environment. Identify which differences from production limit each result. Assess only applicable risks. Explain exclusions, missing prerequisites and unresolved thresholds.

| Decision | How to verify |
|---|---|
| Is this the build under review? | Verify the source revision, builder identity, provenance and digest against trusted metadata. Compare the tested and promoted artifacts. Check production configuration, migrations, enabled flags and debugging defaults |
| Does the product work? | Run a clean start, upgrade from a supported version and smoke test through the real entry point. Verify critical journeys, denial, failure and retry. Compare planned and discovered tests across target platforms, including skips and flakes |
| Are access and supply chain controlled? | Exercise privilege and tenant boundaries, revocation and redacted logging. Check dependency inventory, scoped CI permissions, scan coverage, release credentials, resolved findings and approved exceptions. For clients inspect the actual distributed package, update rejection and recovery |
| Can versions coexist? | Exercise old and new readers and writers, backfill interruption, duplicate messages, schema and cache compatibility. Verify the last reversible step and how to reconcile writes after it |
| Can the system operate under stress? | In an approved environment compare a representative load and degraded dependency with baseline. Check user success, tail latency, errors, saturation, queue growth, deadlines, bounded retries, cancellation and recovery. For a local app check device resources and offline behavior where relevant |
| Will an operator notice failure? | Trace a synthetic request or client error across boundaries with redacted identifiers. Exercise a safe alert path. Verify dashboard labels, routing to the responsible operator, support instructions and a working stop mechanism |
| Are measurements trustworthy? | Reconcile one eligible business outcome and its retry against durable state. Verify denied and withdrawn choices, data minimization, freshness, lost signals, test traffic isolation and the behavior during a collector outage |
| Can the system recover? | Rehearse rollback or forward repair including data written by this version. Restore a representative backup to an isolated target where needed. Check correctness and compare elapsed recovery time and data loss with agreed limits |

Use the [rollout and recovery sequence](references/rollout.md) for a migration, staged deployment, first launch or rollback decision. For each applicable requirement record the build, environment, expected threshold, observed result, dated evidence, status and owner. Use verified, failed, missing or excluded with reason. Mark stale or mismatched evidence as missing for this candidate.

## First launch and support

For a first launch without traffic history, establish an explicit provisional target from intended usage and representative rehearsal. State the assumptions and uncertainty. Verify a safe path to stop new activity, protect already accepted work and assist affected users. Use a limited first cohort only with permission. Check who receives failures, what the user sees during an outage and how to resolve a request with an uncertain result. Validate the support contact or in-product help path with synthetic data in a controlled channel.

## Answer a readiness question

Check critical journeys, delivery, security, operations and recovery together. Include product-specific obligations from the deployment guide. Verify the plan covers actual failure modes even when every listed check passed. Bind the evidence to the resolved target and a valid review window. For a first launch choose concrete rehearsal targets and label unknowns. When only a design, catalog or prototype is available, state which capabilities are documented and which require a candidate and environment.

Give the owner the decision first in their language. Name the affected feature, strongest verified result and the most important unresolved risk. For example, “Bản thử đã đặt được lịch. Chưa nên mở cho khách vì chưa kiểm tra được việc phục hồi lịch sau sự cố.” Complete all safe independent checks before asking for access.

## Recommend a decision

Hold on a failed or unverified required condition. Identify the smallest retest that would resolve it and who can perform it. Check exceptions against the project's existing policy, authorized owner, scope, expiry and compensating measures. Recommend the next stage only when the agreed criteria are met. Distinguish a readiness recommendation from authorization to publish or operate on production.
