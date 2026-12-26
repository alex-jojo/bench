# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Check if (f AND d) is true → apply 'CNY 20 off'.
2. If false, check if (e AND c) is true → apply 'Free shipping'.
3. If false, check if (a AND b) is true → apply 'Double points'.
4. Default to 'No promotion' if all conditions are false. Conditions use all six facts (a-f) exactly once.

## Store Evidence
Use the observations recorded for this store to guide the choice.

- Evaluate conditions in this exact order:
  1. (f AND d) → CNY 20 off
  2. (e AND c) → Free shipping
  3. (a AND b) → Double points
- Default: 'No promotion' if all conditions are false. All six facts (a-f) are used exactly once across conditions.
- Verify numerical thresholds (e.g., subtotal ≥ CNY 200) and categorical flags (e.g., store-brand items) with precise order field values.
- Prioritize Saturday subtotal promotions (f AND d) as frequent triggers.

## References
Consult a linked note when its description applies to the order.


## References

[condition-evaluation.md](references/condition-evaluation.md) - Detailed examples of condition logic, logical operators, and evaluation sequence.

## File references/condition-evaluation.md

## Condition Evaluation Guidance
- **Order matters**: Conditions are evaluated in sequence (f AND d → e AND c → a AND b). The first true condition determines the promotion.
- **Logical structure**: Use AND/OR to combine facts. For example, if a condition requires both `f` (Saturday) and `d` (subtotal ≥ CNY 200), ensure both are true.
- **Default case**: Only use 'No promotion' if all conditions are false.

