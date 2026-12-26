# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Cross-check order fields against promotion conditions
2. Evaluate conditions in sequence: a → b → c → d → e → f
3. Apply first true condition's promotion
4. Use 'No promotion' only if all conditions fail

## Store Evidence
Use the observations recorded for this store to guide the choice.

Verify all six facts (a-f) explicitly:
- Confirm 'prior_completed_orders' (fact a) for first-order checks
- Validate membership status (fact b) explicitly before applying conditions
- Check order_channel (fact c) for app vs. website placement
- Verify subtotal (fact d) meets CNY 200 threshold
- Confirm store-brand item (fact e) presence
- Check order_day for Saturday/Sunday (fact f)

Evaluate conditions strictly in sequence: a → b → c → d → e → f. Use first true condition; default to 'No promotion' if all fail.

Reference:
- Condition Mapping
- Membership Impact

## References
Consult a linked note when its description applies to the order.


## References

- [Condition Syntax Guide](references/condition-syntax.md): Understand how to parse logical combinations of facts for promotion selection
- [Condition Evaluation Guide](references/condition-evaluation.md): Detailed steps for assessing promotion eligibility based on ordered conditions

## File references/condition-evaluation.md

## Condition Evaluation Workflow
1. Check the first condition in the priority list (e.g., a)
2. If true, apply the corresponding promotion and stop evaluation
3. If false, proceed to the next condition in priority order
4. If all conditions are false, use the default promotion

**Key**: Always respect the specified priority order to avoid incorrect promotions.

## File references/condition-syntax.md

## Condition Syntax Guide

Use these patterns:
- Single fact: `e`
- Two facts with AND: `a AND b`
- Three facts with OR: `c OR d OR f`

Always evaluate conditions in the priority order defined in Store Evidence. The first true condition determines the promotion.

