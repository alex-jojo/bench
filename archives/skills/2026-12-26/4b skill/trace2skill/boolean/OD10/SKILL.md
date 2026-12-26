# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Check condition d (subtotal ≥ CNY 200). If true, apply 'CNY 20 off'.
2. Else check condition e (store-brand item). If true, apply 'Double points'.
3. Else check condition f (Saturday/Sunday). If true, apply 'Free shipping'.
4. If all conditions false, apply 'No promotion'.

## Store Evidence
Use the observations recorded for this store to guide the choice.

Always evaluate conditions in strict sequence: a → b → c → d → e → f. Verify each fact's interpretation (e.g., confirm 'prior_completed_orders' is zero for a = true). Ensure each fact is used exactly once across conditions. Map facts to promotions: (a) First order → Double points, (b) Member → Double points, (c) App → CNY 20 off, (d) Subtotal ≥ CNY 200 → CNY 20 off, (e) Store-brand → No promotion, (f) Weekend → Free shipping. [Condition Evaluation Guide](references/condition-evaluation.md) for detailed logic on fact usage and condition ordering.

## References
Consult a linked note when its description applies to the order.


## File references/condition-evaluation.md

## Condition Evaluation Guide

- **Condition 1**: Check if any of a, b, c are true. 
- **Condition 2**: Check if d or e is true. 
- **Condition 3**: Check if f is true. 
- **Default**: Apply when none of the above are met. 

Each condition uses unique facts (a, b, c, d, e, f) exactly once.

