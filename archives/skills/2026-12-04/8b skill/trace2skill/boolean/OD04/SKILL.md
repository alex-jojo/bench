# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
1. Sequentially check conditions in exact order: **a → b → c**
2. Validate fields (e.g., order_channel, subtotal, day_of_week) against raw data
3. Apply first true condition's promotion; default to 'No promotion' if all false
4. Use [Condition Evaluation Guide](references/condition-evaluation.md) for syntax parsing

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Fact Verification Checklist
- Confirm `prior_completed_orders` equals 0 for fact a
- Check `membership_status` is 'Member' for fact b
- Validate `order_channel` matches 'App' for fact c
- Ensure subtotal meets CNY 200 threshold for fact d
- Verify store-brand item presence for fact e
- Check order day for Saturday/Sunday (fact f)

### Condition Evaluation Rules
1. Evaluate conditions in strict order: **a → b → c**
2. First true condition determines promotion; defaults (d/e/f) apply only if all are false
3. Validate all order fields against raw data before logic application

## References
Consult a linked note when its description applies to the order.

- [Condition Evaluation Guide](references/condition-evaluation.md): Strict rules for numerical thresholds, boolean facts, and condition ordering
- [Logical Parsing Guide](references/logical-evaluation.md): AND/OR logic examples and operator precedence


## File references/condition-evaluation.md

## Condition Evaluation Rules
1. Conditions use single facts or AND/OR combinations
2. Evaluate in order: **a → b → c**; defaults (d/e/f) apply only if all false
3. Use strict equality for boolean facts (e.g., 'Membership status is "Member"')
4. Compare numerical thresholds directly (e.g., subtotal ≥ 200)
5. Example: (b AND f) OR (d AND e) would trigger a promotion if either combination is true

## File references/logical-evaluation.md

## Logical Evaluation Rules
1. Conditions use OR between facts, AND between groups
2. Evaluate in order: first true condition determines promotion
3. Example: (b AND f) OR (d AND e) triggers promotion if either combination is true
4. Always verify operator precedence in complex conditions

