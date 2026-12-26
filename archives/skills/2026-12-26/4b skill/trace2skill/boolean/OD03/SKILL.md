---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Evaluate the three conditions in order: a → b → c → d → e → f. Apply the first true condition's promotion.
2. If none are true, use the default 'No promotion'.

## Store Evidence
Use the observations recorded for this store to guide the choice.

1. Check conditions in strict order: a (first order) → b (member) → c (app) → d (subtotal ≥ 200) → e (store-brand) → f (weekend). The first true condition determines the promotion.
2. Verify all six facts explicitly: a-f are used exactly once across conditions.
3. Membership status (b) is explicitly checked: 'Member' makes (b) true, 'Regular customer' makes (b) false.
4. Weekend (f) is checked first for 'Free shipping' promotions in observed cases.
5. App (c) and store-brand (e) are checked for 'Double points' or 'CNY 20 off' based on condition order.

## References
Consult a linked note when its description applies to the order.
