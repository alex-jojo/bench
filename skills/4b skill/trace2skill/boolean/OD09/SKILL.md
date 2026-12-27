---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

## Store Evidence
Use the observations recorded for this store to guide the choice.

1. Evaluate conditions in strict order: a (first order) → b (membership) → c (app) → d (subtotal ≥ CNY 200) → e (store-brand) → f (weekend). 
2. Map facts to promotions:
   - (a and b) → 'Double points'
   - (c and d) → 'CNY 20 off'
   - (e or f) → 'Free shipping'
3. Verify order_day field for weekend classification and check subtotal threshold before discounts.
4. Ensure all six facts are applied to conditions; use default only if all conditions are false.

## References
Consult a linked note when its description applies to the order.
