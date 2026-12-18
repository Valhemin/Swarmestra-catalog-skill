---
name: ui-ux-product-design
description: Map user intent to a screen flow and recovery paths before choosing components or writing a detailed interface spec.
---
# Design the journey

Identify the actor, entry point, current state, intended outcome and cost of a wrong action. Trace the shortest successful path before deciding how many screens it needs.

For each decision, record what the user knows, available action, resulting state, visible feedback and way back. Include permission changes, an interrupted request, retry, stale data and the outcome of leaving midway where applicable. Track which draft fields survive each transition.

Example — changing a delivery address. An editable order can open a prefilled form and return to the order with a confirmed address. A locked order explains the cutoff and gives a support route. If the order locks during save, show the authoritative state and preserve the draft for recovery. On timeout, check the current address before resending.

Walk both paths at narrow and wide widths and with keyboard navigation. Specify the confirmation signal and the next focus target. Hand off only the decisions that affect implementation and the unresolved product choices.
