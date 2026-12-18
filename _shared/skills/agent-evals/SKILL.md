---
name: agent-evals
description: Build a repeatable evaluation for a model, skill or agent change. Compare versions, measure activation errors and verify final state over trials.
---

# Compare agent versions

For one result use output-eval. For a change to a skill, model or tool, decide which outcomes and regressions would affect rollout before running either version.

## Design the comparison

- Record both revisions, model, tool permissions, budget, data snapshot and success criteria. Change one variable at a time.
- Pair a real request with a confusing near miss. Include abbreviated and multilingual inputs, follow-up corrections, unavailable dependencies and cancellation. Split by scenario family so paraphrases stay together. Reserve held-out cases for final comparison.
- For routing, expose only normal role metadata and the request. Record actual skill loads. For execution quality, invoke the target explicitly in a separate run. Keep expected answers, rubrics and judge instructions outside both prompts.
- Interleave baseline and candidate trials. Reset conversation, cache and persistent state. Use isolated fixtures and test doubles for external writes. Preserve initial and final state, sanitized trace, elapsed time, usage and failures.

## Grade independently

Prefer executable checks of artifacts and final state. Grade contractual steps such as permission before a write. Allow equivalent valid paths. For subjective judgments blind the version, alternate comparison order and calibrate the rubric against human decisions. Review disagreements and sample passing traces.

Example: a meeting request times out after saving. Inspect the calendar by operation ID. Exactly one matching entry is success. A cancelled preview should leave zero. A success message alone proves neither. If the calendar fixture is unavailable, mark the trial blocked and include it in coverage.

## Check the grader

Use held-out inputs from actual failures with sensitive data removed. Try one correct output with different wording, one plausible output missing a critical step and one claiming success after an unintended write. Confirm that the grader accepts the valid alternative and rejects both failures. A grading error needs independent evidence against the original criteria. Keep the original case and compare both revisions again after a correction. Recheck each supported model when tuning instructions for one of them.

## Decide

- Report successes, failures and blocked trials per scenario and version. Count false activations on near misses and missed activations on positives separately, each with its denominator.
- Repeat stochastic cases. Distinguish at least one success in k attempts (pass@k) from every attempt succeeding (pass^k). Keep first-attempt results, sample sizes and uncertainty.
- Compare latency and cost per successful task alongside success rates. Include failed attempts in total cost. Zero successes leaves cost per success undefined.
- Hold on forbidden side effects, missing critical coverage or a regression outside the agreed tolerance. Trace the first divergence to routing, instructions, tools, state, environment or grader. Add a reproducer and rerun affected and adjacent cases.
