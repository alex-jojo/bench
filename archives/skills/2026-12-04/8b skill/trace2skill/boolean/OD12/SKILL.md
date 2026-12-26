# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. List all six facts (a-f) from the order.
2. Evaluate conditions in this fixed sequence: a → b → c → d → e → f. Apply the first true condition's mapped promotion.
3. Verify numerical thresholds (e.g., subtotal ≥ CNY 200) and logical operators (AND/OR) in conditions.
4. Use 'No promotion' only if all conditions are explicitly false.

## Store Evidence
Use the observations recorded for this store to guide the choice.

1. **Strict Evaluation Order**: Check conditions in this sequence: a → b → c → d → e → f. Numerical thresholds (e.g., d: subtotal ≥ CNY 200) take priority over temporal conditions (e.g., f: weekend). Verify all facts match exact order values.
2. **Promotion Mappings**: 
   - "Double points" = b (membership)
   - "CNY 20 off" = c AND d
   - "Free shipping" = e OR f
   - "No promotion" = all false
3. **Membership Priority**: Treat 'Regular customer' as non-member. Confirm 'Member' status explicitly. Membership (b) overrides other conditions when true.
4. **Logical Operators**: Use AND/OR as defined. For example, 'c AND d' requires both app placement and subtotal ≥ CNY 200.

## References
Consult a linked note when its description applies to the order.

- [Condition Mapping](references/condition-mapping.md): Promotion logic and priority rules.
- [Logical Operators](references/logical-operators.md): Guidance for parsing AND/OR conditions.


## File references/condition-mapping.md

## Condition-Promotion Mapping

The three conditions and default map to:
1. **Double points**: b (membership)
2. **CNY 20 off**: c AND d
3. **Free shipping**: e OR f
4. **No promotion**: default

Always verify the order's facts match the condition syntax exactly.

## File references/logical-operators.md

## Logical Operators

When conditions involve AND/OR, parse the order fields to confirm all required facts are explicitly present. For example, 'c AND d' requires both app placement and subtotal ≥ CNY 200.

