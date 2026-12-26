# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. **Sequential evaluation**: Apply conditions in exact order (a → b → c → d → e → f). The first true condition determines the promotion. 2. **Logical decomposition**: For conditions with AND/OR, verify all fact dependencies explicitly. 3. **Numerical verification**: Confirm subtotal thresholds (e.g., CNY 200) directly from order data. 4. **Default fallback**: Use 'No promotion' only when all conditions are definitively false.

## Store Evidence
Use the observations recorded for this store to guide the choice.

1. **Condition order enforcement**: Evaluate conditions strictly in sequence (a → b → c → d → e → f). First true condition dictates promotion. 2. **Fact mapping**: Use these exact groupings: (a AND b) → 'Double points', (c AND f) → 'Free shipping', (d AND e) → 'CNY 20 off'. 3. **Verification checklist**: Confirm all six facts (a-f) are used exactly once. Validate numerical thresholds (e.g., subtotal ≥ CNY 200) directly. Cross-check 'prior_completed_orders', 'order_channel', and 'order_day' against raw data.

## References
Consult a linked note when its description applies to the order.

- [Condition Evaluation Guide](references/condition-evaluation.md): Prioritize conditions and verify fact mapping


## File references/condition-evaluation.md

## Condition Evaluation

### Exact Order & Fact Mapping
1. Check conditions in this order: (a AND b) → 'Double points', (c AND f) → 'Free shipping', (d AND e) → 'CNY 20 off'.
2. Ensure all six facts (a-f) are used exactly once across conditions.

### Example:
If a=TRUE, b=TRUE, c=TRUE, f=TRUE:
- (a AND b) = TRUE → Apply 'Double points'
- Skip other conditions due to earlier true result

### Default Rule
If all conditions fail, apply 'No promotion'.

