---
name: Money safety
category: Correctness
default: off
description: Rules for code that computes prices, discounts, fees, currencies, refunds or balances
when: code computes prices, discounts, fees, currency, refunds, wallets or balances
---
- Store and compute money in integer minor units or a decimal type; never binary floats for accumulation. Round once, at a defined step, with a defined mode.
- Keep separate tracks separate (e.g. seller/settlement amount vs buyer-facing amount). Never derive one track from the other by converting back; compute both from source values in the same function.
- A new fee/tax/discount must be applied in every track/branch that computes totals; missing one branch silently skews money.
- Currency exponent comes from ISO 4217 (JPY 0, USD 2, KWD 3); store the currency code beside every amount and never add amounts of different currencies.
- Default rounding is half-even (banker's) where regulators or finance do not mandate half-up; whichever is chosen, document it and use it everywhere.
- Splitting an amount across parts: allocate the remainder (largest remainder) so parts sum to the total.
- Name variables by role (`sellerAmount`, `buyerAmount`), not by field suffix.
- Markups/multipliers apply by money TYPE (goods price vs fee vs voucher value), not by call site. Keep each constant separate and multiply in the documented order; merged constants change the last bits.
- Discount thresholds are measured on the base of whoever pays the discount. Document the reason next to the code so nobody "fixes it for consistency".
- Per-market values (currency, decimals, tax, surcharges) live in ONE config table; adding a market = adding an entry, never `if (country === ...)`.
- Preview/quote and checkout must use the same formulas and bases; test parity between them.
- Any formula change needs golden/snapshot tests. A red snapshot means numbers changed: stop and ask for a ruling, never update the snapshot to make it green.
- If the formula is duplicated in another service, change both and say so.
- Every payment/refund path needs an idempotency key, a timeout-and-query job for lost callbacks, and a periodic reconciliation against the external statement; fix differences by compensating entries, never by editing posted records.
