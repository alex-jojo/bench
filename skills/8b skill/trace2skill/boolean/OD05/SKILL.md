# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Cross-reference all order fields with the six defined facts
2. Evaluate conditions in the sequence: (a AND d) > (b AND c) > (e AND f)
3. Select the first true condition's mapped promotion
4. If all conditions false, apply default promotion 'No promotion'

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Fact Verification Checklist
1. Confirm 'prior_completed_orders': 0 = fact a (first order)
2. Check 'membership_status' = 'Member' = fact b (true)
3. Verify 'placed_through_app' = true = fact c
4. Ensure subtotal >= CNY 200 = fact d
5. Check for store-brand items = fact e
6. Confirm order date is Saturday/Sunday = fact f

### Condition Evaluation Order
Evaluate in this strict sequence: (a AND d) > (b AND c) > (e AND f). The first true condition determines the promotion. Default to 'No promotion' if all are false.

### Promotion Mapping
- (a AND d) → 'Double points'
- (b AND c) → 'CNY 20 off'
- (e AND f) → 'Free shipping'
- Default → 'No promotion'

## References
Consult a linked note when its description applies to the order.

[condition-evaluation.md](references/condition-evaluation.md) - Detailed logic for condition prioritization, fact verification, and promotion mapping


## File references/condition-evaluation.md

## Condition Evaluation Guidelines
1. **Priority Order**: Always check conditions in the sequence (a AND d) → (b AND c) → (e AND f). This ensures all six facts are validated explicitly.
2. **Mapping Rules**: 
   - (a AND d) → 'Double points'
   - (b AND c) → 'CNY 20 off'
   - (e AND f) → 'Free shipping'
   - Default → 'No promotion'
3. **Validation Steps**: 
   - Confirm first order (a) and subtotal (d) for 'Double points'
   - Verify membership (b) and app placement (c) for 'CNY 20 off'
   - Check store-brand item (e) and weekend placement (f) for 'Free shipping'

