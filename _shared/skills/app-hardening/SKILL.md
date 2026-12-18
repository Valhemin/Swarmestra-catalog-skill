---
name: app-hardening
description: Harden an app against reverse engineering, exposed secrets and tampered releases. Use for Electron, mobile, web or update integrity.
---
# Protect an app and its release path

Use for defensive changes to an authorized project or verification of its release. For an evidence-only review, stay read-only and use the supplied records. Treat client code, local state and network inputs as observable or modifiable. A bundled algorithm can be studied. Define the asset and the operation that must stay protected before choosing controls.

## Trace one sensitive operation

Identify the build, platform, distribution channel, constraints on offline use and trusted decision maker. Trace one real path such as unlocking an export, opening a workspace or installing an update. Include deep links, background tasks and IPC entry points where present. State what a modified client could still do and the impact.

- Keep signing keys in the release system and privileged credentials on a trusted service. Limit client tokens by scope and lifetime. Use platform storage for user credentials. Include logs, crash reports, environment substitution and update bundles in the exposure review. If a real secret shipped, notify the owner for revocation or rotation and assess prior releases without printing its value.
- Enforce access at the trusted operation using verified identity, tenant, object and action. Recheck session changes. Treat entitlement flags, hidden controls, local licenses and attestation as inputs. For offline use, define the permitted capability, expiry, revalidation and recovery. Record the residual risk when an operation must run entirely on a user-controlled device.
- Minimize shipped proprietary logic where the architecture permits. Keep debug symbols, source maps, source archives and private build metadata in restricted diagnostic storage unless publication is explicitly intended. Preserve the artifact-to-symbol mapping. Measure optimization against crash diagnostics, performance and accessibility.

## Verify the build that users receive

Open the relevant [platform checks](references/platforms.md). Match the project's actual SDK, release flavor, signing identity and supported OS versions. Inspect production output, including files beside the main archive. Confirm signing or deployment provenance independently of a digest supplied with the package. Use isolated fixtures for negative tests.

| Check | Positive evidence | Negative or recovery case |
|---|---|---|
| Access | Authorized action succeeds once | Expired, wrong-account or unauthorized request returns no protected data and creates no unintended side effects |
| Package | Expected signer or trusted build provenance and approved public files | Unexpected signer, private key fixture or unintended source map fails the release check |
| Updates | Trusted newer build installs and retains supported user data | Invalid, stale or wrong-channel metadata is rejected before activation. An interrupted update leaves a recoverable installation |
| Degraded mode | Known-good session follows offline policy | Unavailable attestation or connectivity follows documented restrictions and recovery, without silently granting new privileges |

For each applicable test retain the artifact identifier or digest, channel, environment, check, expected and observed result, and a redacted evidence location. Mark **verified**, **failed**, **unverified** or **not applicable** with a reason. Bind exceptions to an owner and a retest. Hold a release recommendation on failed or missing critical evidence. State residual risks directly. A passed test count measures coverage of those cases, never a probability of preventing reverse engineering.

Use [OWASP MASVS resilience](https://mas.owasp.org/MASVS/11-MASVS-RESILIENCE/) for mobile threats and [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) for service controls.
