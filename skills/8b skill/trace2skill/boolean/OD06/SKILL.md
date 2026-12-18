# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Read the order's six facts (a-f). 2. Apply the condition evaluation priority: a → b/e → c/d/f. 3. Verify store-brand items (e) explicitly first. 4. Select the first true condition's mapped promotion or default 'No promotion' if all fail. 5. Cross-check with [condition-evaluation.md](references/condition-evaluation.md) for edge cases.

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Condition Evaluation
1. **Priority Order**: (1) Check **a** (first order) first. (2) If false, evaluate **b OR e** (member or store-brand item). (3) If false, check **c AND d AND f** (app, subtotal ≥200, weekend). Apply first true condition's promotion: a → Double points, b/e → CNY 20 off, c/d/f → Free shipping. Default: No promotion.

### Field Validation
- Explicitly verify **a** (prior orders == 0), **b** (membership status 'Member'), **c** (order_channel 'app'), **d** (subtotal ≥200), **e** (store-brand item), **f** (Saturday/Sunday).
- Confirm **e** (store-brand) directly via product_brands/descriptions. Validate **c** (app) explicitly; 'Website' invalidates it.
- Treat **d** as false if subtotal < CNY 200. Always cross-check all facts against task data.

### Logical Combinations
- Use **OR** for b/e, **AND** for c/d/f. Evaluate conditions in strict priority order. Never assume app placement or membership status.

## References
Consult a linked note when its description applies to the order.


## References

Use [condition-evaluation.md](references/condition-evaluation.md) for detailed examples of how condition order affects promotion selection.

## File references/condition-evaluation.md

## Condition Evaluation Examples

**Example 1**: If `a` (first order) is true, apply **Double points** regardless of other conditions.

**Example 2**: If `a` is false but `b OR e` (member or store-brand item) is true, apply **CNY 20 off**.

**Example 3**: If all conditions fail, use the default: **No promotion**.

