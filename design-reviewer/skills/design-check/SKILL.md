---
name: design-check
description: Check a UI change for missing states, visual consistency and regressions before handoff or merge.
---
# Check an interface before handoff

Identify the affected task, the agreed design and the available evidence. Prefer existing tokens, requirements and component examples. A review request produces findings. For requested fixes, keep edits scoped to the affected UI and preserve other files.

1. Exercise the primary action, cancellation and return path. Check hierarchy, grouping and wording against the intended task.
2. Populate the screen with long localized content, empty data, an in-flight request, a failure followed by retry and a successful result. Verify which actions remain usable and whether input survives.
3. Compare narrow and wide layouts. Check overflow, labels, text resizing, contrast against the actual background and non-color state cues.
4. Navigate with a keyboard. Check visible focus, reading order, announcements and where focus returns after dismissing an overlay.
5. Record viewport, state, observed behavior, expected behavior, impact and evidence for each discrepancy. Mark anything a static mock cannot prove as untested. After a fix, repeat the same scenario and a neighboring flow.
