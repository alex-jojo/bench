# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Extract all six facts (a–f) from the order.
2. Evaluate conditions in this exact order: (a) → (b AND c) → (d AND e AND f).
3. Use the first true condition's mapped promotion.
4. Confirm condition syntax: use one fact or combine facts with AND/OR.
5. If all conditions fail, apply 'No promotion'.
6. Cross-reference [channel-conditions.md](references/channel-conditions.md) for app/website ambiguities.

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Condition Evaluation Rules
1. **Exact Order**: Evaluate conditions in sequence: (a) → (b AND c) → (d AND e AND f). First true condition dictates promotion.
2. **Fact Mapping**: 
   - (a) → Double points (first order)
   - (b AND c) → Double points (member + app)
   - (d AND e AND f) → CNY 20 off (subtotal ≥200, store-brand, weekend)
3. **Default**: 'No promotion' if all conditions fail.
4. **Key Examples**: 
   - Saturday orders (f) with subtotal ≥200 (d) trigger 'CNY 20 off' (confirmed in H10).
   - App orders (c) with membership (b) apply 'Double points' (validated in success records).

## References
Consult a linked note when its description applies to the order.

[references/channel-conditions.md](references/channel-conditions.md) | Resolve app/website channel ambiguities and numerical threshold misreads with step-by-step checks.


## File references/channel-conditions.md

## Channel-Specific Conditions
1. Check if the order was placed via app (fact c) or website (fact c false).
2. For promotions tied to app orders, ensure fact c is explicitly true.
3. For numerical thresholds (e.g., fact d), compare the stated subtotal directly to the required value (e.g., CNY 200) without assumptions.

