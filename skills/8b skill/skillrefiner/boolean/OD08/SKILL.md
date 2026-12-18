---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

## Store Evidence
Use the observations recorded for this store to guide the choice.

## Rules

1. **Free shipping** applies if the merchandise subtotal before discounts and excluding shipping is at least CNY 200 (`d`).
2. **CNY 20 off** applies if the order was placed through the app (`c`), includes a store-brand item (`e`), or was placed on Saturday/Sunday (`f`).
3. **Double points** applies if the customer is a member (`b`) and the order includes a store-brand item (`e`).
4. **No promotion** is the default if none of the above conditions are met.

## Condition Order
Evaluate conditions in this priority:
1. `d` (Free shipping)
2. `c` (CNY 20 off)
3. `e` (Double points)
4. `f` (CNY 20 off) (overrides `e` if true)

## Notes
- `d` takes precedence over all other conditions to ensure `Free shipping` is applied when eligible.
- `c` and `f` both trigger `CNY 20 off` but are evaluated after `d`.
- `e` triggers `Double points` only if `d`, `c`, and `f` are false.

