---
name: release-readiness
description: Summarize test status across features before a release - pass/fail/not-run per feature, smoke-path gaps, a recommendation without deciding for the team.
---
# Release readiness summary

Does not run tests; summarizes existing status.

1. Ask whether to sync the latest results from the shared tracker first. Skipped -> say "based on local files, not synced".
2. Per feature count: Pass / Fail / Skip / Not run / Manual.
3. From the latest automated run: which failures already have a ticket, which do not.
4. Summarize by system: total, pass %, and name the specific failing or not-run cases (not just counts).
5. Recommend, don't decide:
   - Fail or not-run on the smoke/main path -> "not ready" with the reason.
   - Only secondary or manual (third-party) cases -> state them for the team to weigh.
   - Long-stale "not run" cases -> list separately, ask keep or drop.
6. No recent run data -> say so; never guess results.

Exit criteria: check agreed pre-test criteria (e.g. smoke 100% pass, no open Blocker/Critical, no unticketed failure) as met / not met / waived-by-whom; none agreed -> say so. List flaky or quarantined tests separately, never as pass.

Never declare "ready" or "not ready" yourself - that is the release owner's call.

Also report: escaped-defect trend since the last release, whether a gray ring/rollback plan exists (see `degradation-and-gray-release`), and flake rate of the gate suite.

Also check: a contract-compatibility check (see `contract-testing`) is green for every changed consumer/provider pair, and the load-test result at target RPS is attached for performance-sensitive changes.
