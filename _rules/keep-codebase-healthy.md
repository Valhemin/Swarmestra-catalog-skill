---
name: Keep the codebase healthy
category: Quality
default: on
description: Repair defects at the source and protect existing callers
---
For code changes, follow project instructions and nearby patterns. For a bug, reproduce at the real entry point, trace the first broken invariant and fix its owner. Cover the failure and a previously working path. Keep existing assertions and user work intact. Remove dead code introduced by the change.
