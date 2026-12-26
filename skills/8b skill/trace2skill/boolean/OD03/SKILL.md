# Complete skill directory

## File SKILL.md

---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Sequentially verify all six facts (a-f) against the order data.
2. Prioritize membership validation (fact b) to invalidate non-member conditions.
3. Confirm all ANDed facts in conditions are explicitly present.
4. Evaluate conditions in strict order: first true condition dictates the promotion.
5. Use the default "No promotion" only if all conditions are explicitly false.
6. Verify promotions against historical records (e.g., H11-H15) for edge cases.

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Six Facts to Verify
1. **Fact a**: Check if this is the customer's first order (zero prior completed orders).
2. **Fact b**: Confirm membership status is "Member".
3. **Fact c**: Verify order was placed through the app.
4. **Fact d**: Ensure subtotal (before discounts/shipping) ≥ CNY 200.
5. **Fact e**: Check for store-brand items in product_brands.
6. **Fact f**: Confirm order day is Saturday/Sunday.

**Evaluation Order**: Always check conditions in sequence (a → b → c → d → e → f). Use the first true condition; default to "No promotion" only if all are false.

**Dependencies**: Fact b (membership) invalidates non-member conditions. Conditions must be evaluated strictly in order.

## References
Consult a linked note when its description applies to the order.

- [classification-evidence.md](references/classification-evidence.md): See how to correctly evaluate conditions and verify order fields.


## File references/classification-evidence.md

## Condition Evaluation Examples
- **Weekend check**: Orders on Saturday/Sunday (f=true) override subtotal conditions (d) only if evaluated second.
- **Channel verification**: 'Website' ≠ 'App' (c). Always match exact field values.
- **Store-brand items**: Require explicit 'store-brand' label in order items (e).
- **Membership validation**: Fact b (member status) invalidates non-member conditions.

