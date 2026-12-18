---
name: money-handling
description: Implement currency rounding, discounts, settlement and refund calculations with exact amounts and reconciliation.
---

# Money handling in commerce backends

Apply the `money-safety` rule; this skill is the working method.

## Before coding
1. List every money TYPE involved (goods price, shipping fee, tax, voucher value, cap, budget, refund) and which multipliers/markups apply to each type.
2. List every TRACK (e.g. settlement/seller vs buyer-facing, base vs converted currency) and which function computes each. Both tracks are computed from source values, never one from the other.
3. For each threshold (min order, max discount, budget), write down whose money it is and therefore which base it is measured on.
4. Find every place the formula lives: display pricer, cart preview, checkout/order creation, admin reports, other services that copied it.

## Implementing
- One conversion module with few explicit functions (e.g. `toMarket`, `toMarketGoodsPrice`, `fromMarketGoodsPrice`); never inline `x * rate`.
- Removing a markup has its own inverse; a plain reverse conversion does not remove it, by design. Round-trips are not identity.
- Represent money as a value object (amount + currency, Fowler's Money pattern): arithmetic across currencies throws; comparisons and sums stay inside the type.
- Allocate in exact minor units by largest remainder. Break ties by stable line identity. Ten units across three equal lines yield 4, 3 and 3 in canonical order even when the input order changes. Persist allocations for later refunds.
- Reconcile provider-specific precision with currency metadata. Record the rounding mode and stage. Test fees, partial refunds and a repeated refund request after a lost response. Cumulative confirmed refunds must stay within the captured amount.
- Decimals come from ISO 4217 minor units per currency (JPY 0, USD 2, KWD 3), not a global `* 100`.
- Per-market config in one table (currency, decimals, taxes with min values, lead times, surcharges); markets differ, do not assume uniform tax.
- Type guards for "is supported market" so config lookups need no casts.
- Keep shipping-carrier axis separate from market/currency axis even if they coincide today.

## Verifying
- Golden tests with real-looking cases per market and per voucher type; a red snapshot means stop and get a ruling.
- Parity test: preview total == checkout total for the same cart.
- Edge cases: allocation remainder (100 split 3 ways), zero-decimal and three-decimal currencies, zero, minimum unit, rounding boundaries, cap hit exactly, discount > subtotal, multiple vouchers stacking order, refund of partially discounted items.
- Update API contract docs for every money field added/changed.
- Claims that "X is currently wrong" must be verified against code (`grep`, `git show`) before acting; survey docs go stale.
