# Compare designs when the boundary is unclear

Use a real maintenance problem. Choose the most likely next change and an important failure case. Sketch how a caller uses each option, what information crosses the boundary and how it fails. Include the option of extending the current implementation.

Example — both a list and a detail page save an address. One route supports drafts.

| Question | Shared form that saves | Shared fields with a feature controller |
|---|---|---|
| Who owns validation and pending writes? | Form needs every endpoint and draft mode | Address feature controller owns the save contract |
| Who owns layout and focus? | All screens inherit one flow | Reusable fields handle labels and errors, screens compose layout |
| What changes for a new draft policy? | Form and every caller choosing flags | Draft policy and its contract tests |
| What if the flows are identical? | One existing feature form may already suffice | Extra indirection needs a concrete benefit |

Walk both designs through a repeated submit and server rejection. Count independent decisions and caller assumptions, including migration work. Prefer the simpler contract that keeps variants safe. Record a durable decision only where the project needs one, including the evidence that would change it.
