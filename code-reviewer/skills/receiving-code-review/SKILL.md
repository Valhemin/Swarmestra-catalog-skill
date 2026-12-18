---
name: receiving-code-review
description: Verify incoming review feedback against the current implementation before applying fixes or explaining disagreement.
---
# Resolve review feedback

Identify the exact revision and affected callers. Group dependent comments and determine what behavior each suggestion is intended to protect. A comment can identify a real defect while proposing an incompatible fix.

1. Check the requirement, the affected entry points, compatibility promises and existing tests. Reproduce a reported failure with a small example when possible.
2. For each item choose accept, adapt, disagree or unresolved. Explain that choice with a location, test result or concrete counterexample. If context is missing, isolate the decision it would change.
3. When changes are requested, fix correctness and data-loss risks first. Preserve coverage and unrelated edits. Rerun the relevant tests after the last change.
4. Return a concise resolution per thread. Include evidence and any remaining risk. Post replies externally only when authorized.

Example — a reviewer proposes removing an old field. Check the oldest supported reader against a payload lacking the field. If decoding fails, preserve the old field through a migration, add a compatibility case and identify when removal becomes safe.
