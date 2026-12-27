---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Check if condition a (first order) is true. If yes, apply 'No promotion'.
2. Check if condition d (subtotal ≥ CNY 200) is true. If yes, apply 'CNY 20 off'.
3. Check if condition e (store-brand item) is true. If yes, apply 'Double points'.
4. If none apply, use 'No promotion'.

## Store Evidence
Use the observations recorded for this store to guide the choice.

Evaluate conditions in this order: 1) Check a (first order) first. 2) Check d (subtotal ≥ CNY 200) next. 3) Check e (store-brand item) last. Apply the first true condition. Default: 'No promotion'. Verify 'prior_completed_orders' for a, 'merchandise_subtotal_cny_before_discounts_excluding_shipping' for d, and 'order_items' for e. Ensure 'membership_status' is false for 'Regular customer' to avoid misapplication.

## References
Consult a linked note when its description applies to the order.
