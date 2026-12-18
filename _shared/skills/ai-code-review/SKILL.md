---
name: ai-code-review
description: Review a patch for behavioral regressions, security, concurrency, maintainability and missing tests. Prioritize by user impact.
---
# Review a change from its public entry point

Read the requested behavior, base revision, diff, nearby tests and real callers. Keep the review read-only unless the user requests edits. Choose depth by the decisions affected. A one-line authorization or cache-key change can affect every tenant.

| Change | Trace | Evidence |
|---|---|---|
| Local rendering or copy | Owning component, approved terms, layout | Rendered state at relevant widths and existing interactions |
| Shared component, route or schema | Public contract, defaults, state owner, alternate consumers and existing data | Original path, another consumer and one deliberately different case |
| Writes, auth, IPC, money, migration or update | Trusted identity, authorization, ordering, retries, failure recovery, older versions and deployment | Allowed and denied outcomes, durable effects, recovery and release evidence as applicable |

## Inspect the risky paths

1. Verify imports, APIs and flags against the installed versions. Check runtime validation, absent fields, null, zero, time boundaries, encoding and compatibility. Inspect denied and error paths for disclosure or unintended effects.
2. Follow a state transition through the user interaction, router, service and storage. Identify decisions copied between layers, duplicate component variants, conflicting state, cycles and private imports. Point to a specific divergence or cost of a future change. Preserve adapters that enforce a real contract.
3. For concurrent work, write down an interleaving of two requests. Check lost updates, double delivery, stale results and cancellation. Trace resources, deadlines, unbounded calls, query counts, cleanup and errors hidden by fallbacks. For release changes check artifact contents, trusted signing and recovery.
4. Compare names, units, docs and adjacent comments with behavior. Look for misleading examples, outdated workarounds and undocumented failure or mutation contracts. Prefer one clear name over a line-by-line explanation. Check whether a reader can identify the owner and the invariant a comment protects.
5. Read the test diff independently. Check the expected outcome against the request or a verified example. Identify removed assertions, broad snapshots, hidden skips or fixtures that compute expectations using the same production logic. Ask which realistic defect could still pass. Run relevant checks within scope.

Lead with findings by impact. For each give a precise location, input or event order, observed or predicted consequence, minimal repair and regression case. Distinguish reproduced failures from reasoned risks. If no actionable defects surface, state the reviewed scope and meaningful verification gaps.
