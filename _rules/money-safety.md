---
name: Money and rounding
category: Correctness
default: off
description: Verify amounts, currency precision, discounts, fees, refunds and balance changes
when: code computes prices, discounts, fees, currency, refunds, wallets or balances
---
- Represent each amount with its currency and an exact decimal or integer minor-unit value. Verify scale against the applicable currency and provider contract. Keep computation separate from display.
- Use the agreed rounding mode and boundary for each track. Reconcile allocations to the original amount, including remainder and deterministic tie-breaking. Calculate settlement and buyer totals from their authoritative inputs.
- Keep quote and checkout formulas consistent. Preserve posted amounts during recalculation. Test thresholds, partial refunds, repeated callbacks and rounding boundaries against approved examples.
- Bind payment and refund retries to the original operation. Reconcile unknown outcomes with the provider before retrying. Record corrections as auditable compensating entries. Flag unexplained changes to expected amounts for review.
