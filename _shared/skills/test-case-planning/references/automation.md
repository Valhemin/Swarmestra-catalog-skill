# Make verification repeatable

## From a clean workspace to a verdict

1. Inspect the repository's task runner, test projects, CI, services and fixture ownership. Use the existing verification entry point. When setting up automation, provide one documented local command for the required checks. Make CI consume the same commands and supported runtime versions.
2. Start isolated dependencies, apply schema changes to disposable data, seed synthetic accounts and wait on readiness signals with a deadline. Use unique run IDs, temporary directories, per-worker state and controlled external effects. Keep production credentials outside the test environment.
3. Run the checks, capture every exit status, retain machine-readable reports and always close processes and clean owned data. A cleanup failure must be visible alongside the original failure. Write reports to a new run directory. Upload only approved redacted evidence. Check discovery, target versions, filters, worker exits, platform coverage and retries.
4. Diagnose failures from the first relevant trace. Fix the underlying issue within scope, reproduce the failure and rerun affected tests after the last edit. Keep previous failures visible. Preserve test assertions and project quality thresholds. Verify changes to fixtures, snapshots and expected values against independent requirements.
5. Automate each repeatable manual regression that has a dependable observable result. Leave only specific gaps for human verification, such as screen-reader usability, novel visual intent, hardware behavior unavailable to CI or an external approval. State which environment or decision is missing. Finish all available checks independently.

## Choose when to run each check

| Trigger | Checks |
|---|---|
| Local edit | Focused regression, nearest boundary, type and structural checks, affected user path |
| Pull request | Clean build, lint, unit, impacted integrations, contracts, critical journeys and security checks. Widen selection when common code, dependencies, configuration or routing changes |
| Scheduled or broad regression | All supported target combinations, race and order variation, long-running recovery and representative performance. Keep release-critical checks in the release decision |
| Candidate | Install or start the exact package, upgrade supported fixtures, smoke critical paths and denied actions, verify provenance and rehearse recovery. Follow the release owner's criteria |
| Authorized deployment | Confirm deployed identity, run permitted synthetic checks and observe agreed signals. Pause progression if the cohort or telemetry is insufficient |

Use a stable visual environment and approved baseline for screenshot comparisons. For browser flows combine accessible locator assertions with an accessibility scanner when available. For asynchronous work wait for an observable result. For non-deterministic models repeat cases under matched settings and verify final state independently. CI should reject focused tests and preserve flaky outcomes using runner features supported by the installed version.

## Optional check for runner reports

Use the project runner's own exit status and the [suite checker](../scripts/check_suite.py) together. The checker reads local UTF-8 JUnit XML and full Playwright JSON reports with Python 3.9+. Run it from the installed skill directory on a clean, dedicated suite. Use the runner's native checks for other formats.

Create a reviewed list of required identities from the acceptance criteria and test inventory **before** the candidate run. Do not generate the expected list from the same report being checked. Example for unit and browser checks:

```json
[
  ["junit", "Draft", "store"],
  ["playwright", "webkit", "draft.spec.ts", "Edit", "save"]
]
```

JUnit identities use classname (empty string if absent) and case name. Playwright identities use projectName (empty string for an unnamed project), every suite title from the file through nested groups, then the spec title. Keep parameterized titles distinct. For JUnit targets that reuse the same identifiers, verify each environment separately. Pass all expected shards from one run together and check the scheduled shard inventory in CI.

```sh
python3 -I scripts/check_suite.py /policy/required.json /run/unit.xml /run/browser.json
```

The command returns nonzero for missing required cases, empty reports, duplicate identities or JSON fields, invalid counts, reported failures, skips or visible retries. Extra successful cases are permitted. It expects ordinary unnamespaced JUnit suites and test cases or full Playwright JSON with results and statistics. Unsupported formats require the native reporter. JUnit exporters may omit earlier attempts, so check retry and worker history at the source. Preserve the runner exit status even if the checker passes. Check artifact identity and evidence freshness separately.

## Evaluate test quality

Identify which plausible defect each critical assertion would detect. Reproduce an existing bug or temporarily change one decision in a disposable copy, such as dropping a tenant condition or changing an expiry comparison. Verify the correct case fails for the intended reason. If a wrong result still passes, strengthen the relevant assertion or move the check to the boundary that observes the effect.

Measure uncovered critical behaviors, branch gaps on changed logic, retry-only passes, skipped or blocked targets, escaped defects and elapsed feedback time. Keep denominators visible. Do not use a universal coverage percentage or test count as a release decision.
