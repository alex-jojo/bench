# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. List all six facts (a–f) from the order verbatim.
2. Evaluate conditions in strict sequence (a → b → c → d → e → f), stopping at the first true condition.
3. Validate numerical thresholds (e.g., subtotal ≥ CNY 200) and cross-check order_channel (app/website) against condition requirements.
4. Confirm Saturday orders (f) and store-brand items (e) override subtotal-based promotions (d) if they appear later in the sequence.
5. Use 'No promotion' only if all conditions fail. Verify output matches exactly one of the four options.

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Condition Evaluation
1. **Strict order enforcement**: Evaluate conditions in sequence (a → b → c → d → e → f). The first true condition determines the promotion. Saturday orders (f) and store-brand items (e) may override subtotal-based promotions (d) if they appear later in the sequence.
2. **Numerical thresholds**: Validate numeric requirements (e.g., subtotal ≥ CNY 200) against the order data directly.
3. **Channel specificity**: Confirm 'app' channel matches promotion conditions; 'Website' is mutually exclusive.
4. **Fact combinations**: Use AND/OR to combine facts (e.g., e AND f) as per task structure. Each fact is used exactly once across conditions.
5. **Default fallback**: Apply 'No promotion' only when all conditions fail.

## References
Consult a linked note when its description applies to the order.

- [Condition Evaluation Examples](references/condition-evaluation.md): See how to parse complex condition combinations like (e AND f) or (d OR c)


## File references/condition-evaluation.md

## Condition Evaluation Examples

1. **Priority Order**: Conditions are checked sequentially. If (e AND f) is true, it overrides (d) even if (d) is also true.
2. **Syntax**: Use `AND` for multiple facts (e.g., e AND f), `OR` for alternatives (e.g., d OR c).
3. **Default**: Only applies when all three conditions are false.

