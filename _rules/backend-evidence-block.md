---
name: Evidence block on done
category: Quality
default: off
description: Every "done" claim on code work carries a 4-line evidence block with real command output
when: team wants a fixed 4-line evidence block (Swarmestra already injects its own evidence rule)
---
Any claim that a task, phase or turn is done MUST end with this block. Missing block = not done.

```
## Evidence — <scope>
- <command run> → <result: exit code / pass-fail counts>
- <command run> → <result>
- Files: <files changed>
- Not verified: <what you could not run> → <who runs it / when>
```

- All four items are mandatory; write `none` instead of dropping a line.
- Paste real output of the project's gate (typecheck, lint, tests). Never rewrite results from memory.
- A phase with test tasks shows two runs: RED (fails for the missing feature) then GREEN.
- Evidence must come from the final code state: any edit after the run invalidates it; re-run.
- Hedging is a red flag: "should work", "probably", "basically done" means no evidence.
- Calls to staging/prod: record HTTP status + trimmed response shape only, with PII and real ids removed. Never paste tokens.
