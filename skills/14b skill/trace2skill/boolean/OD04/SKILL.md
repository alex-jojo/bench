# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Verify each fact (a-f) against the order details:
   - Confirm order channel matches fact c (app vs. website)
   - Validate membership status for fact b
   - Check subtotal for fact d
2. Evaluate conditions in the specified order (Condition 1 → Condition 2 → Condition 3), stopping at the first true condition:
   - Condition 1: (a AND b) → Double points
   - Condition 2: (c AND d) → CNY 20 off
   - Condition 3: (e OR f) → Free shipping
3. If all conditions are false, apply the default promotion (No promotion).
4. Use the structured fact-to-promotion mapping in referenced guides for accurate selection.

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Facts to Verify
- a: First order (zero prior completed orders)
- b: Membership status is 'Member' (not 'Regular customer')
- c: Order placed through the app
- d: Merchandise subtotal ≥ CNY 200 (before discounts, excluding shipping)
- e: Order includes a store-brand item
- f: Order placed on Saturday or Sunday

### Critical Evaluation Checks
- Explicitly verify membership status: 'Regular customer' negates fact b
- Directly compare subtotal to CNY 200 threshold using exact order data
- Follow strict condition evaluation sequence (Condition 1 → 2 → 3)

### Example Scenarios
- H04: (b AND d) triggered 'Double points' (Member + CNY 200+)
- H05: All conditions false → 'No promotion'
- H06: (a AND e) triggered 'Double points' (first order + store-brand item)
- H08: (e OR f) triggered 'Free shipping' (store-brand item + weekend order)

## References
Consult a linked note when its description applies to the order.

[Condition Mapping Examples](references/condition-mapping.md): Detailed examples of fact-to-condition associations.
[Combined Condition Evaluation](references/combined-conditions.md): Methodology for testing fact combinations.
[Fact-to-Promotion Mapping](references/classification-evidence.md): Condition-to-promotion rules and priority order.
[Condition Evaluation Examples](references/condition-evaluation.md): Correct/incorrect evaluation sequence examples.


## File references/classification-evidence.md

```markdown
# Fact-to-Promotion Mapping

## Condition Priority Order
1. (a AND b) → Double points
2. (c AND d) → CNY 20 off
3. (e OR f) → Free shipping

## Default
No promotion

## Key Mappings
- a: First order
- b: Membership is 'Member'
- c: Order placed via app
- d: Subtotal ≥ CNY 200
- e: Store-brand item present
- f: Order placed on weekend

Always apply the first true condition in this sequence.

## File references/combined-conditions.md

## Combined Condition Evaluation Guide
1. List all true facts from the order
2. Generate all possible logical combinations (AND/OR) of 2-3 facts
3. Check each combination against condition syntax rules
4. Prioritize conditions in the order specified by the task
5. If no combination matches, apply the default promotion

## File references/condition-evaluation.md

## Condition Evaluation Checklist
### Correct Sequence
1. Check Condition 1: (a AND b)
2. If false, check Condition 2: (c AND d)
3. If false, check Condition 3: (e OR f)
4. If all false, apply default
### Common Errors
- Skipping condition order (e.g., evaluating Condition 3 first)
- Misinterpreting 'order_channel' as app when it's website

## File references/condition-mapping.md

## Condition Mapping Guide

### Example 1: Condition 1 (a AND b)
- Fact a: First order (order history shows zero prior completed orders)
- Fact b: Membership status is "Member" (not "Regular customer")

### Example 2: Condition 2 (c AND d)
- Fact c: Order placed via app (check order channel)
- Fact d: Subtotal ≥ CNY 200 (exclude shipping and discounts)

### Example 3: Condition 3 (e OR f)
- Fact e: Store-brand item present (check product list)
- Fact f: Order placed on weekend (Saturday/Sunday)

