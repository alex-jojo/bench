---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Verify the complete order against all six facts (a-f)
2. Apply conditions strictly in sequence: a → b → c → d → e → f. Use the first true condition.
3. Default to 'No promotion' if no conditions are met
4. Validate 'order_channel' exactly and confirm numerical fields directly

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Condition Evaluation & Promotion Mapping
1. **Strict Evaluation Order**: Check conditions in this sequence: a → b → c → d → e → f. First true condition determines promotion; defaults to 'No promotion' if all are false.
2. **Promotion Mappings**:
   - a (first order): 'No promotion'
   - b (member): 'Double points'
   - c (app): 'CNY 20 off'
   - d (subtotal ≥200): 'Free shipping'
   - e (store-brand): 'No promotion'
   - f (weekend): 'CNY 20 off'
3. **Field Validation**:
   - Confirm 'order_channel' explicitly (e.g., 'App' vs 'Website')
   - Verify 'order_day' for weekend (f) first, then check other conditions
   - Ensure 'product_brands' includes store-brand items for (e)
4. **Verified Patterns**:
   - (a AND c) → 'CNY 20 off' (H05)
   - (e AND c) → 'CNY 20 off' (H03)
   - (e OR f) → 'Free shipping' (H04)
   - (a AND b) → 'Double points' (H14)

## References
Consult a linked note when its description applies to the order.

condition-evaluation.md - Detailed condition priority, promotion mappings, and evaluation examples
