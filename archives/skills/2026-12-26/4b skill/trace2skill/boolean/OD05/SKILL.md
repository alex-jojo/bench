---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Check conditions in order: a (first order) → b (membership) → c (app) → d (subtotal ≥ CNY 200) → e (store-brand) → f (weekend). Apply the first true condition's promotion.
2. If none are true, use the default promotion 'No promotion'.
3. Always verify all six facts are used exactly once across conditions.
4. For combined conditions: 'd and e' → 'CNY 20 off'; 'd or e' → 'CNY 20 off' if either is true.
5. Membership status (b) takes precedence over other conditions when applicable.

## Store Evidence
Use the observations recorded for this store to guide the choice.

1. Evaluate conditions in strict order: a → b → c → d → e → f. Apply the first true condition's promotion. If all false, use the default.
2. Ensure each fact (a-f) is used exactly once across the three conditions.
3. For combined conditions: 'd and e' triggers 'CNY 20 off'; 'd or e' triggers 'CNY 20 off' if either is true.
4. Membership status (b) overrides other conditions when applicable.
5. Use AND/OR logic as specified (e.g., 'a and c', 'd or e').
6. Validate all six facts against conditions before applying promotions.
7. Use feedback to re-evaluate conditions if a submission is confirmed incorrect.

## References
Consult a linked note when its description applies to the order.
