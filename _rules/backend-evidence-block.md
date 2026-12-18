---
name: Evidence block on done
category: Quality
default: off
description: Four-line handoff with observed checks and remaining gaps
when: team wants a fixed 4-line evidence block (Swarmestra already injects its own evidence rule)
---
When a team requests a fixed handoff, finish with four short lines. Include safe excerpts only.

- Changed — scoped files and behavior.
- Checked — actual command, target, exit status and relevant output.
- Observed — user-visible result or invariant verified.
- Remaining — failed or unrun checks, reason and recovery step, or none.

Missing access is a gap. Mark the affected result unverified.
