---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. **Weekend check**: Confirm order_day is Saturday/Sunday (fact f) to apply 'Free shipping'.
2. **Condition evaluation**: Sequentially check a (first order), b (member), and c (app order). Apply the first true condition's mapped promotion.
3. **Default fallback**: If all conditions fail, default to 'No promotion'.
4. **Validation**: Explicitly verify all facts against raw order data without assumptions.

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Condition Evaluation Guidelines
1. **Priority order**: Check weekend placement (f) first for 'Free shipping'. Evaluate remaining conditions in this exact sequence: a (first order) → b (member) → c (app order). The first true condition determines the promotion. Default to 'No promotion' if all conditions fail.
2. **Promotion mapping**:
   - a (first order) → "Double points"
   - b (member) → "CNY 20 off"
   - c (app order) → "Free shipping"
   - Default (all false) → "No promotion"
3. **Validation rules**:
   - Verify 'prior_completed_orders' == 0 for a.
   - Confirm 'membership_status' == "Member" for b.
   - Check 'order_channel' == "App" for c.
   - Ensure 'subtotal' ≥ CNY 200 for d (not used here).
   - Confirm 'product_brands' includes store-brand items for e (not used here).
   - Validate 'order_day' is Saturday/Sunday for f.
4. **Syntax rules**: Use one fact or combinations joined by AND/OR (e.g., a AND c). Ensure all six facts (a-f) are used exactly once across conditions.

## References
Consult a linked note when its description applies to the order.
