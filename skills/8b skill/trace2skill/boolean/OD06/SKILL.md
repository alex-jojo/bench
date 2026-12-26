# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. **Verify order_channel**: Cross-check exact value ('App' vs. 'Website') for condition c. Misreads invalidate condition truth values.
2. **Evaluate conditions sequentially**: Apply a → b AND c → d → e OR f in order. Stop at first true condition.
3. **Prioritize weekend checks**: Explicitly confirm 'Saturday'/'Sunday' for condition f (overrides other conditions).
4. **Cross-validate**: List all six facts explicitly, mapping each to its defined promotion trigger before selection.
5. **Refer to [condition-evaluation.md](references/condition-evaluation.md) for detailed examples and prioritization rules.

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Fact Verification Checklist
- **order_channel**: Confirm exact value ('App' vs. 'Website') for condition c
- **subtotal**: Verify ≥ CNY 200 for condition d
- **store-brand item**: Check presence for condition e
- **membership**: Confirm 'Member' status for condition b
- **order day**: Explicitly verify 'Saturday'/'Sunday' for condition f
- **sequence**: Evaluate conditions in order: a → b AND c → d → e OR f. Use first true condition. Default to 'No promotion' only if all false.

### Condition-Promotion Mapping
1. **Condition a (first order)**: 'Double points'
2. **Condition b AND c (member via app)**: 'CNY 20 off'
3. **Condition d (subtotal ≥200) or e (store-brand item) or f (weekend)**: 'Free shipping'
4. **Default**: 'No promotion' (all conditions false)

### Priority Rules
- Store-brand items (e) override other conditions
- Weekend orders (f) trigger 'Free shipping' even if subtotal <200
- Example: H04 (Saturday order) → 'Free shipping'; H09 (weekday, subtotal <200) → 'No promotion'

## References
Consult a linked note when its description applies to the order.


## References

[condition-evaluation.md](references/condition-evaluation.md) | Detailed steps for condition prioritization and promotion selection

## File references/condition-evaluation.md

## Condition Evaluation Examples
- **First order (a)**: Always overrides other conditions. Example: H01 → 'Double points'
- **App placement (c)**: Check 'order_channel' field exactly. Website orders do not satisfy app-specific conditions.
- **Store-brand item (e)**: Confirm via 'brand' field in items list. Overrides other conditions if true.
- **Weekend orders (f)**: Validate order_date against Saturday/Sunday. Example: H04 (Saturday) → 'Free shipping'
- **Priority sequence**: a → b AND c → d → e OR f. Apply first true condition's mapped promotion.

