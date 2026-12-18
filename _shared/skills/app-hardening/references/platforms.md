# Release verification by platform

Select the target and distribution channel from the manifest and release pipeline. Check a copy of the final artifact in an isolated test environment. Compare the observed publisher, package ID and channel with a separately trusted release policy. Keep private keys out of these checks.

## Web and API

Inspect the emitted client chunks, public asset manifest, static files, server-rendered payloads, service worker cache and public source-map URLs. Use fake canaries to test that private configuration stays out of browser output. Check private diagnostic uploads separately. Verify the deployed revision against trusted build provenance.

Exercise a protected endpoint with two test tenants and an expired session. Verify status, response fields, persisted state, emitted events and cache isolation after account switching. A hidden button only affects presentation. Check the policy at the protected operation. Test stale clients after a deploy and recovery from a broken cached asset. [OWASP authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

## Electron and desktop

- Inspect the packaged app's main process, preload and renderer configuration. Isolate contexts, enable renderer sandboxing, keep Node integration off for remote content and limit navigation, permissions, new windows and external URL schemes to approved destinations. Check CSP against the actual resources loaded.
- Expose narrow capabilities through preload. Validate the sending frame, origin, payload, session and target in each privileged handler. Test with trusted and disallowed fixture senders, including a child frame. Rejection must occur before disk, process or network effects. [Electron security](https://www.electronjs.org/docs/latest/tutorial/security)
- Review the package inventory, unpacked resources, native modules, developer assets and diagnostics. ASAR packages files and provides no confidentiality. For supported macOS and Windows releases, verify the packager supplies the expected archive hash and pairs `EnableEmbeddedAsarIntegrityValidation` with `OnlyLoadAppFromAsar` before signing. Verify the final binary settings. Check files outside the archive separately. Use the distribution's signed package policy on Linux. [ASAR integrity](https://www.electronjs.org/docs/latest/tutorial/asar-integrity)
- On macOS verify the shipped app with `codesign --verify --deep --strict --verbose=2 MyApp.app`. Inspect signer and team with `codesign -dv --verbose=4 MyApp.app`. Check notarization and platform acceptance on a clean supported machine for direct distribution. On Windows run `signtool verify /pa /v MyApp.exe` for the installer and installed executable, checking the expected publisher. Test supported upgrade paths. [Electron signing](https://www.electronjs.org/docs/latest/tutorial/code-signing) · [Apple verification](https://developer.apple.com/library/archive/technotes/tn2206/_index.html) · [SignTool](https://learn.microsoft.com/en-us/windows/win32/seccrypto/signtool)

## Android

Verify a distributed release APK with `apksigner verify --verbose --print-certs app.apk`. Compare the signer with the expected app-signing certificate for that distribution and signing lineage. A Play upload key and the distributed app signer can differ. Test actual delivered splits when the pipeline produces a bundle. Verify release permissions, debugging settings and public resources. Exercise reflection, serialization, deep links, native bindings and crash symbolication on the optimized build. Keep R8 mappings private. [APK verification](https://developer.android.com/tools/apksigner) · [Android optimization](https://developer.android.com/topic/performance/app-optimization/enable-app-optimization)

If Play Integrity is in scope, bind the verdict to the current operation and verify it on the backend. Test absent, stale and mismatched evidence. Measure unsupported clients and errors before enforcing a tiered response. Keep normal authorization in place. [Play Integrity](https://developer.android.com/google/play/integrity/overview)

## Apple mobile platforms

Check the distribution identity, bundle identifier, entitlements and provisioning for the selected channel. Inspect embedded resources and keep debug symbols in the corresponding private release store. Check sensitive local data protection and behavior on a real supported device.

For App Attest, bind the key to the intended account and app environment. Use a unique server challenge, verify attestation and subsequent assertions server-side, enforce freshness and test replay rejection with controlled fixtures. Exercise unsupported devices, reinstall, key loss and service outage against the documented fallback. [Apple App Attest](https://developer.apple.com/documentation/devicecheck/establishing-your-app-s-integrity)

## Updates and recovery

For store-managed updates, verify channel, signing continuity and supported migration using a test track. For an application updater, check the trusted root, authenticated metadata, expiry, version and target digest before activation. Test rejection of a wrong signer, an older version and a truncated download. Preserve the last usable version and data on interruption. Use an explicitly authorized recovery path, such as a newer signed repair, that respects downgrade protection. [The Update Framework](https://theupdateframework.io/docs/overview/)
