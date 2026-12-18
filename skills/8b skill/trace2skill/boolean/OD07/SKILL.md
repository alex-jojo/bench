# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

• Sequentially evaluate conditions in order (a→b→c→d→e→f), stopping at first true condition. • Verify fields against exact order data (e.g., 'Wednesday' ≠ weekend). • Prioritize fact f (weekend) and d (subtotal ≥ 200) first. • Confirm promotion text matches available options. • Validate syntax: conditions use one fact or combined facts (AND/OR) without reuse.

## Store Evidence
Use the observations recorded for this store to guide the choice.

1. Evaluate conditions strictly in order: a → b → c → d → e → f. Use first true condition or default. 2. Verify exact field values: 'Saturday/Sunday' for f, 'store-brand' for e, and numerical thresholds (subtotal ≥ CNY 200). 3. Default mappings: a → 'No promotion', b → 'Double points', c → 'CNY 20 off', d → 'Free shipping'. 4. Ensure conditions use one fact or combined facts (AND/OR) without reuse. 5. Cross-check promotions against exact option texts.

## References
Consult a linked note when its description applies to the order.


## References

[Condition Examples](references/condition-evaluation.md) - Walkthroughs of condition priority, syntax, and promotion mapping.

## File references/condition-evaluation.md

### Condition Evaluation Examples

#### Example 1: First-time member
- Conditions: a (first order) AND b (member)
- Evaluation: a is true → apply 'No promotion' (default for a)

#### Example 2: Weekend purchase
- Conditions: f (Saturday/Sunday) OR d (subtotal ≥ 200)
- Evaluation: f is true → apply 'CNY 20 off' (default for f)

Always process conditions in the exact sequence specified in the task structure.

