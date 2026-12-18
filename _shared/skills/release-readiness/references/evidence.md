# Compare a local release candidate with its evidence

This optional check works offline with Python 3.9+ and the standard library. Use a trusted local copy of the [checker](../scripts/check_evidence.py). It reads files only. Run from the installed skill directory with paths to the candidate, independent policy and results.

```sh
python3 -I scripts/check_evidence.py /work/candidate.zip /policy/plan.json /work/qa/results.json
```

## Inputs

Obtain the candidate digest from verified release metadata. Have the release owner or trusted CI establish a unique run ID and the required check IDs with their expected environments independently of the results. Use distinct IDs for each required platform and shard. Replace example values with actual lowercase SHA-256 digests. Keep the plan and reports in stable, access-controlled storage during verification.

Example plan for one required check, with exactly these fields:

```json
{
  "run": "rc18-a",
  "artifact_sha256": "REPLACE_WITH_TRUSTED_ARTIFACT_DIGEST",
  "required": {"restore-linux": "staging"}
}
```

Export one row per required check with exactly the fields shown below, keeping every attempt in order. Resolve contradictory statuses against the original runner output before exporting. Record the digest of the original redacted evidence file at export time. Use a nonempty regular file beside the results and a filename without directory components. Keep evidence separate from the artifact, plan and results, including hard links. Keep the original reports and any earlier failed runs.

```json
[
  {
    "check": "restore-linux",
    "run": "rc18-a",
    "artifact_sha256": "REPLACE_WITH_OBSERVED_ARTIFACT_DIGEST",
    "environment": "staging",
    "attempts": ["pass"],
    "evidence": "restore-linux.txt",
    "evidence_sha256": "REPLACE_WITH_CAPTURED_REPORT_DIGEST"
  }
]
```

An exit code of 0 means the local artifact and evidence hashes match, the planned checks are accounted for and each records one passing attempt. A nonzero exit holds the comparison. Investigate missing or extra rows, wrong environment, stale run, altered file or a retry such as `["fail", "pass"]`. Resolve the cause with the owner. Keep failed runs and verify a fresh authorized run instead of editing the history.

Review provenance, authenticity of the plan and results, report contents, timestamps, exceptions and coverage independently. Digests detect byte changes relative to supplied expectations. A party able to replace both evidence and expectations could forge a match. The checker cannot grant deployment permission.

## Production assessment

When the project uses this checker for a production decision, have trusted CI invoke the stronger mode for the exact target. Use the existing release policy and an independently reviewed plan. The agent prepares the checks and gathers results. A business owner can describe acceptable disruption and loss in ordinary terms.

```sh
python3 -I scripts/check_evidence.py --production /work/target.json /work/candidate.zip /policy/plan.json /work/qa/results.json
```

Generate the target manifest from the resolved deployment inputs. Use stable, non-secret identities. Include flag versions, migration level, dependency or model revisions and secret version references where they affect behavior. Record an explicit reason for an inapplicable schema. Example manifest for a booking service:

```json
{
  "target": "salon/production/eu",
  "revision": "source-revision-18",
  "config": "deployment-config-42",
  "schema": "bookings-v3",
  "flags": "rollout-7"
}
```

- Extend the basic plan with `manifest_sha256` from the trusted target snapshot and `valid_from` and `expires_at` in UTC, for example `2026-12-18T08:00:00Z`. Set the validity window in advance according to risk and project policy. The start is inclusive and expiry exclusive. Keep the CI clock synchronized.
- Extend every result with `manifest_sha256` from its independently observed candidate context and `observed_at` in the same UTC format. Keep the actual test environment in `environment`. Document differences between staging and production. Never substitute a planned value for a missing observation.
- Use these five prefixes with a nonempty detail in the plan's `required` map. This catalog baseline checks the presence of a named check for each area. Add every other applicable requirement. Name separate targets and shards distinctly.

| Example required ID | Inspect in the report |
|---|---|
| `journey:confirm-and-reopen` | Normal entry, persisted result, failure and safe retry on supported clients |
| `delivery:verified-package` | Trusted origin, clean install or promotion, effective settings and compatibility |
| `security:access` | Denied access and disclosure, credentials, privacy, dependencies and release configuration |
| `operations:detect-failure` | Expected load, observable failure, verified response route and responsible operator |
| `recovery:restore` | Tested rollback or forward repair, restored state and reconciliation of accepted writes |

For a static site, a recovery check can restore a previous version and confirm asset availability. A booking service also needs actual data recovery, migration, notification and duplicate reservation checks. Add explicit cases for payments, external integrations, critical accessibility needs, AI evaluations, required approvals and other applicable controls.

Review the contents, provenance and completeness of the reports independently. A category label alone carries no proof of quality. Bind the promotion job to the reviewed plan digest and immutable inputs. Re-resolve the actual target before promotion and invalidate stale evidence on any material change. A successful comparison supports the next authorized step. Confirm deployment and recovery separately.

[Google SRE launch reviews](https://sre.google/sre-book/reliable-product-launches/) · [SLSA verification](https://slsa.dev/spec/v1.2/verifying-artifacts)
