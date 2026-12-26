# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Extract facts (a-f) from order data. 2. Evaluate conditions in sequence: check weekend (f) → first order (a) → membership (b). Stop at first true condition. 3. Map to promotion using task structure (e.g., f → 'Free shipping', a → 'Double points'). 4. If all conditions fail, apply default 'No promotion'. 5. Validate logical operators and fact syntax match task requirements.

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Order Verification
1. Confirm 'order_channel' (app/website) and 'order_day' (Saturday/Sunday) from raw data.
2. Validate 'prior_completed_orders' to determine first-order status (fact a).
3. Verify product brands (e) via 'product_brands' field. Check membership status (b) for exact value 'Member'.

### Condition Evaluation
- **Strict order**: Evaluate conditions in sequence: f (weekend) → a (first order) → b (membership). Date-based conditions override other factors.
- All facts must be explicitly stated. Use default only if all conditions are false.
- Logical operators: OR requires at least one true fact; AND requires all facts in condition to be true.

## References
Consult a linked note when its description applies to the order.

- [Condition Syntax](references/condition-syntax.md): Parse conditions using single facts or AND/OR combinations.
- [Condition Evaluation](references/condition-evaluation.md): Prioritize multi-fact combinations like (d AND e) → 'CNY 20 off'.


## File references/condition-evaluation.md

## Condition Evaluation

Prioritize multi-fact combinations:
1. Check (d AND e) → 'CNY 20 off'
2. Check (f AND c) → 'Free shipping'
3. Check (b AND a) → 'Double points'
Always validate the first true combination before singular conditions.

## File references/condition-syntax.md

## Condition Syntax Guide

Each instance has three ordered conditions:
1. Use one fact (e.g., `a`) or combine facts with AND/OR (e.g., `c AND e`).
2. Evaluate conditions sequentially; the first true condition determines the promotion.
3. If all conditions are false, apply the default option ('No promotion').

