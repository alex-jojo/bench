---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Read all six facts (a-f) from the order.
2. Evaluate conditions in sequence: first check a, then b, then c. Apply the first true condition's promotion.
3. If none are true, apply default 'No promotion'.
4. Validate each fact's truth value explicitly before proceeding to next condition.

## Store Evidence
Use the observations recorded for this store to guide the choice.

1. **Verify all six facts**: Confirm each of a-f is explicitly true before applying conditions.
2. **Evaluate conditions in strict order**: Check a, then b, then c. Apply the first true condition. If all false, use default 'No promotion'.
3. **Map facts to promotions**: d (subtotal ≥ CNY 200) → CNY 20 off; e (store-brand item) → Double points; f (Saturday/Sunday) → Free shipping.
4. **Ensure fact uniqueness**: Each fact (a-f) is used exactly once across the three conditions.

## References
Consult a linked note when its description applies to the order.

Condition Evaluation Guide - Detailed steps for checking conditions in order and validating fact combinations.
