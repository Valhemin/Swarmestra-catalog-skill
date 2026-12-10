---
name: test-data-cleanup
description: Clean up data that automated tests left on shared or real environments - from a recorded ledger only, per-group confirmation, verify each deletion.
---
# Test data cleanup

Tests that create real data (orders, accounts, addresses) must append to a ledger: `{type, id, howToDelete, cleaned:false}`.

Prevention first: prefer per-test factories that create uniquely named data (run-id prefix) and tear it down in fixture teardown, so most data never reaches the ledger; the ledger covers what teardown missed.

1. Read the ledger, filter `cleaned != true`. Empty -> "nothing recorded", stop.
2. Show a table grouped by type + method: `| Type | IDs | How to delete | Count |`. Rows with no known method -> set apart for manual deletion; never guess a method.
3. Ask for confirmation per group. Never "delete all, report after".
4. For confirmed groups with a clear method: perform it, then re-read the list/screen to confirm each item is gone before the next. Screen or button not as described -> stop on that item, add to "needs clarification".
5. Mark processed items `cleaned: true`, keep other fields unchanged.
6. Report deleted / remaining (and why).

Never: act on anything except exact recorded IDs (no ranges, no "looks similar"); touch production without a separate explicit confirmation.
