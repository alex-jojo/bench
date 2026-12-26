# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

### Promotion Selection Protocol
1. Check conditions sequentially: (e AND d) → f → (c AND a). Apply the first true condition's promotion.
2. Verify all six facts (a-f) directly from the order's raw data to ensure accuracy.
3. If no conditions are met, select 'No promotion' as the default. Confirm final choice matches the first true condition or default, and aligns with the promotion mapping in Store Evidence.

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Condition Evaluation & Promotion Mapping
1. Evaluate conditions in this exact order:
   - **Condition 1**: (e AND d) → 'Double points' (store-brand item + subtotal ≥ CNY 200)
   - **Condition 2**: f → 'Free shipping' (Saturday order)
   - **Condition 3**: (c AND a) → 'CNY 20 off' (app purchase + first-time customer)
2. Verify:
   - Fact a: 'prior_completed_orders' == 0
   - Fact b: 'membership_status' == 'Member'
   - Fact c: 'order_channel' == 'App'
   - Fact d: 'merchandise_subtotal' ≥ CNY 200
   - Fact e: At least one 'product_brand' is store-brand
   - Fact f: 'order_day' is Saturday/Sunday
3. Apply first true condition's promotion. If all false, select 'No promotion' default. Always validate numerical thresholds (e.g., subtotal ≥ 200) using exact order values.

## References
Consult a linked note when its description applies to the order.

[Promotion Mapping](references/promotion-mapping.md)


## File references/promotion-mapping.md

# Promotion Mapping
- **Condition 1 (e AND d)**: 'Double points'
- **Condition 2 (f)**: 'Free shipping'
- **Condition 3 (c AND a)**: 'CNY 20 off'
- **Default**: 'No promotion'

