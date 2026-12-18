# Reuse a component without coupling screens

1. Find the design system entry, token definitions, stories, existing variants, real consumers and visual or interaction tests. Inspect the nearest screen in the same product. Match naming, density, typography, focus, error placement and motion.
2. Compare semantics, keyboard behavior, states, data and ownership. Use an existing primitive when its contract fits. Add a semantic variant or compose a slot when the difference is presentational. Keep a specialized composition inside its feature. Promote it when independent callers share its invariants and evolve together.
3. Keep each mutable value in one owner. Derive filtered data from canonical inputs. A shared hook or composable can reuse logic while creating separate state per call. Lift coordinated state or use the existing scoped store. Use the project client or data layer. Keep network requests, global navigation, permissions and tenant caches out of shared controls.
4. Preserve accessible names, focus return, form behavior, events, defaults, existing themes and supported input methods. Avoid a family of boolean flags implying contradictory states. Use named states or mutually exclusive options within the host framework.

## Example — two delete dialogs

Orders and Saved Searches can share the application's confirmation dialog, semantic danger token, pending state, focus trap and focus return. Each feature owns its wording, authorization, mutation and invalidation. A dialog that discards an unsaved draft may share the frame while retaining an independent lifecycle.

For a double-submit defect, establish which layer failed. If the dialog emits twice while pending, fix that behavior once and exercise both callers with keyboard and pointer input. If duplicate delivery reaches the service, enforce idempotency there too. Simulate rejection, ensure the form stays recoverable, then retry. Verify the draft flow and a non-destructive variant still work.

Compare renders with matching data, fonts, theme and viewport at narrow and wide widths. Verify loading, empty, disabled, error and success states where applicable. Check long translations and reduced motion. Review visual diffs against the approved design before updating snapshots.
