---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Read all six facts (a-f) and evaluate conditions in order: (a) first order status → 'Double points', then (e or f) → 'CNY 20 off', then (b) membership status → 'Free shipping'.
2. Apply the first true condition's promotion. If none apply, use the default 'No promotion'.
3. Validate each fact's exact value (e.g., 'order_channel' == 'app', 'subtotal' >= 200) before applying rules.

## Store Evidence
Use the observations recorded for this store to guide the choice.

1. Evaluate conditions in strict order: (a) first order status → 'Double points', then (e or f) → 'CNY 20 off', then (b) membership status → 'Free shipping'. Default: 'No promotion'.
2. Ensure each of the six facts (a, b, c, d, e, f) is used exactly once across the three conditions.
3. Always validate each fact's exact value (e.g., 'prior_completed_orders' == 0, 'membership_status' == 'Member') before applying rules.

## References
Consult a linked note when its description applies to the order.
