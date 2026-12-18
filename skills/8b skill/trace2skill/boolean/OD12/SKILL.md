---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Confirm the order contains exactly three conditions and one default option.
2. Check conditions in this priority order: (a) first order → (b) member → (c) app order → (d) subtotal ≥200 → (e) store-brand item → (f) weekend.
3. Select the first true condition's mapped promotion.
4. If all conditions fail, select 'No promotion' as the default.
5. Verify each condition uses unique facts (a-f) without repetition and adheres to AND/OR logic.

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Condition Evaluation Protocol
1. **Strict Order**: Evaluate conditions sequentially: a → b → c → d → e → f. Use the first true condition's promotion.
2. **Explicit Verification**: 
   - Confirm 'membership_status': 'Member' (fact b) directly; 'Regular customer' negates it.
   - Check 'prior_completed_orders': 0 for fact a (first order).
   - Validate store-brand item presence (fact e) and Saturday/Sunday placement (fact f) against order data.
3. **Syntax Rules**: Conditions use unique facts (a-f) exactly once, with single facts or combined via AND/OR. Prioritize subtotal thresholds (condition d) early in the sequence.
4. **Default Rule**: Apply 'No promotion' only if all conditions are explicitly false. Always cross-reference order fields with condition syntax before defaulting.

## References
Consult a linked note when its description applies to the order.
