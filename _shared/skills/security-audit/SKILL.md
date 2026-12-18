---
name: security-audit
description: Review defensive controls and evidence for an approved software release. Document coverage, missing evidence and remediation owners.
---
# Review defensive controls for a release

Use the agreed scope, control requirements and supplied evidence. Identify the build, environment, evidence date and responsible owners. Work from approved records, sanitized logs, configuration summaries and existing test results. Keep the review read-only.

1. List applicable requirements for access control, data handling, logging, dependency provenance, change approval and recovery. Map each to the expected evidence and who maintains it.
2. For client releases include the actual package inventory, trusted signing identity, updater rejection evidence and server-side enforcement of protected actions. Check that each record matches the release under review. Separate design evidence, such as a policy, from operating evidence, such as a dated approval or a completed restore exercise.
3. For CI and supply chain evidence, reconcile the tested digest, expected builder, source revision, dependency inventory and distributed artifact. Check whether required scans completed across the intended scope and whether exceptions have an accountable owner, reason and expiry. Review redacted permission and session tests for actual denied effects.
4. For each control record supported, contradicted, missing evidence or outside scope. Reference a redacted artifact and explain its limits. Exclude personal data, credentials and sensitive log content.
5. Identify the owner, corrective action and verification evidence needed to close each material gap. Revisit open items against the updated record and retain the earlier status for comparison.

Example — a written access review policy establishes the expected cadence. A current signed review covering the relevant teams demonstrates execution. A review from another environment leaves this one unverified.

Use the requested delivery format. State the scope and unresolved controls beside the decision. Escalate release exceptions to the responsible owner.
