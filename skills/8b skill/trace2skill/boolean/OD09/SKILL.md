# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Verify the order fields for all six facts (a-f) using exact field values (e.g., 'prior_completed_orders': 0 for fact a).
2. Evaluate conditions in the order they appear in the task definition (a→b→c→d→e→f), stopping at the first true condition.
3. Cross-reference each fact with its corresponding condition (e.g., fact 'a' = first order).
4. Apply the promotion from the first true condition; use 'No promotion' only if all conditions are explicitly false.
5. Validate membership_status field directly against fact definitions (e.g., 'Member' = true for fact b).

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Condition Evaluation & Promotion Mapping
1. **Strict Order**: Evaluate conditions sequentially (a→b→c→d→e→f). The first true condition determines the promotion. Example: When subtotal_cny_before_discounts_excluding_shipping (218) met the CNY 200 threshold (d=True), it was selected before other conditions (a, b, c, e, f were false).
2. **Fact Verification**: 
   - Confirm all six facts (a-f) are explicitly validated against order data
   - Check membership_status field directly against fact definitions: 'Member' (fact b is true) vs. 'Regular customer' (fact b is false)
   - Validate numerical thresholds (e.g., CNY 200 subtotal) directly from order data
   - Ensure store-brand items are explicitly listed in the order
3. **Promotion Mapping**: 
   | Condition | Promotion         |
   |-----------|------------------|
   | d (subtotal ≥ CNY200) | CNY 20 off       |
   | e (store-brand item) | Free shipping  |
   | f (Saturday/Sunday) | Double points |
   Default: No promotion

## References
Consult a linked note when its description applies to the order.

[classification-evidence.md](references/classification-evidence.md) | See how to apply condition priority and default logic with examples


## File references/classification-evidence.md

## Condition Priority Example
- Membership (b) triggers 'Double points' directly.
- App-based order (c) + subtotal ≥ CNY 200 (d) → 'Double points'.
- Store-brand item (e) → 'CNY 20 off'; Saturday/Sunday (f) → 'Free shipping'.
Always use the first true condition in the priority order defined in Store Evidence.

