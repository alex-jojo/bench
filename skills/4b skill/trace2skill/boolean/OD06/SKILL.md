---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

## Store Evidence
Use the observations recorded for this store to guide the choice.

1. Check conditions in order: a (first order) → b (member) → c (app) → d (subtotal ≥ CNY 200) → e (store-brand) → f (weekend). Apply the first true condition.
2. Ensure each fact (a-f) is used exactly once across conditions. Example: a and b → "Double points", c and f → "Free shipping", d and e → "CNY 20 off".
3. Verify numerical thresholds (e.g., subtotal ≥ CNY 200) and product_brand field for 'Store-brand'. Confirm order_channel is 'App' or 'Website'.

## References
Consult a linked note when its description applies to the order.
