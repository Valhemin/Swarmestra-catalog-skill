---
name: bug-report-writing
description: Write self-contained bug tickets for developers from confirmed failures - one ticket per fix, severity by user impact, expected vs actual in product words.
---
# Bug report writing

Precondition: the failure is confirmed a real bug (verified by hand, not a stale test or environment issue). Not confirmed -> ask, don't write. Check for an existing ticket first; a recurrence after a fix is a reopen, not a new ticket.

## Reader is the developer
Self-contained, nothing left to fill in. Product words only: no repo paths, test names, locators, `file:line`, report fields. Never "same as above" - every case states its own expected and actual.

## One ticket per FIX, not per case
Start with one ticket per feature per run. Split only when:
1. Different screen/step (fields of one form stay together).
2. Different kind of defect with a different fix (valid input rejected vs invalid input accepted).
3. Severity gap of two levels or more.
4. Clearly different owner (frontend vs backend) with high confidence.
5. Different system or feature.
Do not split for: different field, data value, case, or screen size with the same defect. Over ~10 cases -> split by screen, then field group. Tell the reader the grouping (cases + reason) before the ticket text.

## Fields
- Title: `[BUG|UPDATE] [BE]? [SYSTEM] symptom` - symptom in about 12 words as seen on screen; `[BE]` only when the backend is the confident owner.
- Severity by user impact, highest of the group: Blocker (main flow unusable, no workaround) / Critical (wrong money or data, security) / Major (broken with a workaround) / Minor (cosmetic). Give a one-line reason; a human decides.
- Steps: short, reproducible by someone new, say where it breaks. Not the 30-line automated setup.
- Per case: Expected (from the case table, full sentence), Actual (from the screenshot, in product words), account and environment used (from run logs or test-user fixtures, never from memory; missing -> "unknown").
- Visible-significant spaces as `␠`. Bullets, not tables (they break when pasted).

## Make it actionable (Bugzilla/Atlassian practice)
- Steps run from a clean state; note reproducibility (always / sometimes / once, with rate) and what you already ruled out (other browser, account, build).
- Include build/version, platform and the smallest input that triggers it; attach evidence (screenshot, console/network error, trace) as links, not pasted logs.
- State the observed behavior only; keep fix suggestions out of the summary.

## Never
State a root cause you only see from outside. Assign by default to QA when the owner is ambiguous - say "unclear" and what to look at. Invent data. File an environment problem as a product bug.

After the fix: re-run exactly those cases; pass -> close, fail -> report the new result (don't assume "not deployed yet").
