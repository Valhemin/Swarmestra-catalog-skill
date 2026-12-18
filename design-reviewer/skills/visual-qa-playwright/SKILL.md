---
name: visual-qa-playwright
description: Use Playwright to compare rendered states across viewports or releases and reproduce visual regressions with artifacts.
---
# Compare rendered states

Identify the baseline revision or approved reference, target route and the change under review. Use the project's browser configuration and test fixtures. If execution is unavailable, describe the missing dependency and leave the visual result unverified.

## Reproduce the same scene

- Use a fresh browser context per case. Match browser build, viewport, device scale, locale, timezone, color scheme, fonts and seed data across both versions.
- Drive the real UI to the same state using accessible locators. Wait for a meaningful ready signal such as a populated result and completed font loading. Control time-dependent data and animations consistently.
- Capture the changed component plus enough surrounding content to detect clipping or reflow. Cover a narrow and wide viewport, keyboard focus and relevant empty, failure and long-content states.

## Investigate a difference

Compare the original, candidate and diff side by side. Locate the first changed element and inspect its computed geometry, font, loaded assets and surrounding layout. Repeat the same version to isolate nondeterminism. Keep masks limited to documented dynamic regions outside the feature.

Preserve the baseline while diagnosing. Update it only for an accepted intentional change. Keep the reason and inspect the resulting images again. Confirm the user can complete the action after the visual change. Record viewport, state, evidence paths and any remaining untested behavior. Avoid sharing screenshots containing private data.
