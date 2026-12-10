---
name: Verify before done
category: Quality
default: on
description: Run the project checks before saying done
---
Before reporting done, run the repo's own test, lint and build commands, fix failures (at most 5 attempts, then stop and report what still fails and why), and report PASS or FAIL with the exact command.
For output no test can decide (answers, reports, copy, plans), grade it with the `output-eval` skill: quality/INSTRUCTION_FOLLOWING + quality/CORRECTNESS by default, PASS or FAIL per rubric.
