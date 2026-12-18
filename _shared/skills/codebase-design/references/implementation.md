# Implementation and comment review

Read the local style guide, formatter, public API and neighboring tests. Match language conventions and the project's documentation language. Keep edits within the requested behavior.

## Design the contract

- State the operation in caller vocabulary. Use clear verbs for effects, predicates for decisions and explicit units at boundaries. Model absent, empty, pending and failed states distinctly when their outcomes differ. Prefer one validated representation over converting the same value at every call.
- Validate external values at the boundary, derive trusted identity separately and authorize the protected operation. Keep policy testable without the UI or transport. Put I/O, resource lifetime and transaction scope where their ordering is visible. Preserve causes internally and surface stable errors.
- Use straightforward control flow. Name a condition when it represents a domain rule. Extract a helper when it hides a real decision or repeated contract. Keep related steps readable together. Address cancellation, partial effects and cleanup before adding retries.
- Let the project formatter, linter and type checker enforce mechanical style. Check public behavior and invariant preservation independently. Avoid speculative wrappers, unrelated renames and unexplained suppressions.

## Choose the right place for an explanation

| Information | Where it belongs |
|---|---|
| Meaning of a value or operation | Name, type, unit or contract |
| Caller-visible preconditions, side effects, failure modes, ownership or compatibility | Language-native public documentation, for example a docstring, JSDoc or Go doc comment |
| A surprising ordering constraint, business exception or platform workaround | Short adjacent comment giving the reason and consequence. For a workaround include the real removal condition and an available reference |
| A rule that must remain true | Constraint or test with independent examples |
| Cross-module trade-off | Existing architecture decision or project map |

Avoid narration, task history, commented-out implementations and fictional issue IDs. Preserve meaningful license notices, generated-file markers, compiler directives and public docs. Edit a generator at its source. Re-check the reason behind a comment against callers, tests or a decision record before changing it.

## Example — an expiration boundary

A one-time offer expires at the start of the next window. A timestamp exactly at the boundary belongs only to the new window.

```ts
/** Returns whether the offer is valid at the supplied instant, before checking redemption. */
export function isOfferActive(nowMs: number, startsAtMs: number, expiresAtMs: number): boolean {
  // Adjacent offers share a boundary. Only the next offer owns that instant.
  return startsAtMs <= nowMs && nowMs < expiresAtMs
}
```

The input contract here assumes validated integer milliseconds and ordered endpoints. Follow the project's own time representation. For a window from 100 through just before 200, check 99, 100, 199 and 200. At 200 also check the adjacent window. Simulate a changed inclusive comparison in a disposable copy to confirm the test detects it. Keep authorization and concurrent redemption checks on the trusted operation.

For a comment-only request, check the actual behavior, document uncertainty where it matters and preserve execution. When a contract changes, update the closest public example, callers and regression tests. Run documentation examples or the existing doc checker where available.
