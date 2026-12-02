# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Confirm the order meets exactly one of the three conditions in this sequence:
   - Does it satisfy (a AND e)?
   - Does it satisfy (d AND c)?
   - Does it satisfy (f AND b)?
2. Select the promotion linked to the first true condition.
3. Use 'No promotion' only if all conditions are false.

## Store Evidence
Use the observations recorded for this store to guide the choice.

Evaluate conditions in this strict order:
1. (a AND e) → 'Double points'
2. (d AND c) → 'CNY 20 off'
3. (f AND b) → 'Free shipping'
Default: 'No promotion' if all conditions fail. Always verify facts in this sequence, using the first true condition. Each of the six facts (a-f) appears exactly once across the three conditions.

## References
Consult a linked note when its description applies to the order.

- [Condition Examples](references/classification-evidence.md) - Detailed examples of condition evaluations and fact mappings.
- [Weekend Promotion](references/weekend-promotion.md) - Specific rules for weekend orders (Saturday/Sunday).


## File references/classification-evidence.md

## Condition Evaluation Examples
- **(a AND e)**: First-order (a) + store-brand item (e) → 'Double points'
- **(d AND c)**: Subtotal ≥200 (d) + app-based order (c) → 'CNY 20 off'
- **(f AND b)**: Weekend purchase (f) + membership (b) → 'Free shipping'
- Always apply the first true condition in the ordered list.

## File references/weekend-promotion.md

## Weekend Promotion
If the order_day is Saturday or Sunday (fact `f`), apply 'Free shipping' promotion regardless of other conditions. This overrides all other rules due to the weekend-specific incentive.

