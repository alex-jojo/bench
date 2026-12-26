---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Confirm all six facts from the order.
2. Check conditions in sequence: a (first order) → b (membership) → c (app) → d (subtotal ≥200) → e (store-brand) → f (weekend).
3. Apply the first true condition's promotion. Use default 'No promotion' if all false.

## Store Evidence
Use the observations recorded for this store to guide the choice.

1. Evaluate conditions in strict order: a (first order) → b (membership) → c (app) → d (subtotal ≥200) → e (store-brand) → f (weekend). Use the first true condition.
2. Verify membership status is explicitly 'Member', not 'Regular customer'.
3. Confirm product_brands field: 'store-brand' confirms e is true, 'third-party' confirms e is false.
4. Map conditions to promotions: d → 'Free shipping', e → 'Double points', f → 'CNY 20 off' (if no other condition is true). Ensure each fact (a-f) is used exactly once across conditions.

## References
Consult a linked note when its description applies to the order.
