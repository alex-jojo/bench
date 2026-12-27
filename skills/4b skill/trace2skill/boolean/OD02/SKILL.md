---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

## Store Evidence
Use the observations recorded for this store to guide the choice.

1. Evaluate conditions in strict order: (f) weekend placement → 'Free shipping'; (a, b, e) first-order member with store-brand item → 'Double points'; (c, d) app and subtotal → 'CNY 20 off'. Default: 'No promotion'.
2. Validate each fact's truth value: a (first order?), b (membership='Member'), c (app?), d (subtotal ≥ CNY 200), e (store-brand?), f (weekend?).
3. Confirm membership status exactly as recorded (e.g., 'Member' vs 'Regular customer').
4. Ensure subtotal meets CNY 200 threshold for applicable promotions.
5. Ensure each fact is used exactly once across conditions to avoid conflicts.

## References
Consult a linked note when its description applies to the order.
