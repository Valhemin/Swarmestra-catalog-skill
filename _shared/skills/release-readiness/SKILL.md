---
name: release-readiness
description: Reconcile QA results, retries, missing cases and artifact evidence for a specific build before a release decision.
---
# Decide whether QA evidence supports a release

Treat “can my customers use it?” as a readiness question. Derive critical outcomes and the check inventory from requirements, supported targets and project policy. Run available safe checks, retaining the exact build and environment. In a new project without a formal release process, establish the baseline before the run and flag any unresolved policy decision. Own this technical work. Ask the user only about a concrete consequence, missing authority or business commitment.

Start with the release owner's scope, supported upgrades, required checks, environments and acceptance criteria. Identify the exact artifact digest, source revision, build configuration, channel and run. Reconcile against the plan approved before examining results. A matching filename, branch or version label alone leaves the artifact unverified.

## Reconcile the evidence

1. Compare planned, discovered and executed case IDs, including every shard, platform and browser. Check timestamps, tool exit status, setup errors, filters and worker failures. Resolve duplicates, mismatched revisions and incomplete reports against the original runner output. Preserve original failure history.
2. Count unique cases by terminal status. Split stable passes, passes after retry, failures, blocked, skipped and unrun cases. Track execution mode separately. A retry pass requires investigation. For an unresolved critical flake, hold until its cause and repeatable clean verification are established.
3. Inspect artifacts for actual expected outcomes and forbidden effects. Confirm results still apply after the final change, rebuild, flag change or migration. Use the [local evidence checker](references/evidence.md) when the target is a local file and independent plan and results are available. For production use its `--production` mode with the resolved target manifest and a validity window, or the equivalent project-native checks. Verify coverage of critical journeys, delivery, security, operations and recovery before recommending release. Keep the existing CI evidence source authoritative.
4. For an instrumented journey, reconcile candidate-specific permission checks, isolated destinations, repeat delivery, collector outages and alert evidence. Verify that optional analytics can be disabled separately.
5. Tie critical gaps to the affected journey, severity, accountable owner, mitigation and precise retest. Check operational, security and recovery evidence with the owners. Record approved exceptions with their scope and expiry under the project's policy.

## Decision

Recommend **hold** when a required check failed, is missing, has stale evidence or is otherwise unresolved. With 98 passing cases and two blocked payment cases, 98/100 reached a verdict and 98/98 of those passed. Hold if the payment cases are required. Report **insufficient evidence** when the candidate or required scope itself is unknown and withhold a go recommendation.

Recommend **proceed to the next authorized stage** only when every applicable requirement has verified supporting evidence and remaining risks meet the agreed policy. State the candidate, evidence, unresolved risks and exact next check. The release owner controls publication.
