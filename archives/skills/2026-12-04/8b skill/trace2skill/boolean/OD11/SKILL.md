# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Read the order's six facts.
2. Check conditions **a → b → c** sequentially. Apply the first true condition's promotion.
3. For condition **c**, evaluate **d → e → f** in order.
4. If all conditions false, use default based on **d, e, f**.
5. Parse logical structure (AND/OR) directly from order data.
6. Cross-check field values against exact task definitions.

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Condition Evaluation
- Evaluate conditions in strict sequence: **a (first order)** → **b (membership)** → **c (app)**. Use the first true condition; do not rely on individual facts alone.
- For the third condition (c), prioritize: **d (subtotal ≥200)** → **e (store-brand)** → **f (weekend)**.

### Critical Field Verification
1. **order_channel**: Confirm 'App' for condition c
2. **merchandise_subtotal_cny_before_discounts_excluding_shipping**: Verify ≥ CNY 200 for condition d
3. **product_brands**: Check for store-brand items (e)
4. **order_day**: Ensure exact day (Saturday/Sunday) for condition f

### Promotion Mapping
- **a (first order)**: 'Free shipping'
- **b (membership)**: 'Double points'
- **c (app)**: 'CNY 20 off' (if not overridden by d/e/f)
- **d (subtotal ≥200)**: 'No promotion' (default unless overridden)
- **e (store-brand)**: 'Free shipping' (overrides default)
- **f (weekend)**: 'Double points' (overrides all lower-priority conditions)

## References
Consult a linked note when its description applies to the order.


## References

- [Condition Evaluation Guide](references/condition-evaluation.md): Steps for evaluating conditions in sequence and handling logical operators
- [Promotion Mapping](references/promotion-mapping.md): Detailed rules for condition-to-promotion mappings

## File references/condition-evaluation.md

## Condition Evaluation Guide

### Priority Rule
- Conditions are evaluated in the order presented: **a → b → c**. For example:
  - If **a** is true, it overrides **b** and **c** even if they are also true.
  - **d, e, f** are evaluated only if **a, b, c** are false.

### Logical Structure
1. Parse each condition's logical structure (AND/OR) directly from order data.
2. For **OR** conditions: any true fact activates the condition.
3. For **AND** conditions: all facts must be true.
4. Use the first true condition; ignore remaining conditions.

### Common Pitfalls
- Do not assume values meet thresholds (e.g., 199 ≠ 200).
- Do not reorder conditions during evaluation.

## File references/promotion-mapping.md

## Promotion Mapping Rules
- **a (first order)**: Always triggers 'Free shipping' regardless of other conditions.
- **b (membership)**: Grants 'Double points' if no higher-priority condition applies.
- **c (app)**: Applies 'CNY 20 off' only if not overridden by d/e/f.
- **d (subtotal ≥200)**: Default to 'No promotion' unless a higher-priority condition exists.
- **e (store-brand)**: Overrides default to 'Free shipping' if not superseded by f.
- **f (weekend)**: Overrides all lower-priority conditions to 'Double points'.

