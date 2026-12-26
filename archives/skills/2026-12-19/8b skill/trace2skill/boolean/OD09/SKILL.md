---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Evaluate conditions in this sequence: check if the order is first-time (a), then membership status (b), then app placement (c). 2. Evaluate numerical thresholds (d) and store-brand items (e) next. 3. Confirm weekend placement (f) last. 4. Apply the first true condition's promotion; use the default if none apply. 5. Always perform explicit type conversion for numerical fields and exact string matching for categorical facts. 6. Cross-check promotion-option mapping using the store's exact condition-to-promotion rules.

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Condition Evaluation & Fact Mapping
1. **Strict Sequence**: Evaluate conditions in this exact order: (a) first order → (b) membership 'Member' → (c) app channel → (d) subtotal ≥ CNY 200 → (e) store-brand item → (f) weekend. The first true condition determines the promotion.
2. **Fact-Promotion Mapping**:
   - a (first order) → Double points
   - b (membership) → CNY 20 off
   - c (app) → Free shipping
   - d (subtotal ≥ 200) → CNY 20 off
   - e (store-brand) → Double points
   - f (weekend) → Free shipping
3. **Validation Requirements**:
   - Confirm 'prior_completed_orders' is exactly 0 for fact a
   - Verify 'membership_status' matches 'Member' exactly (case-sensitive)
   - Ensure 'merchandise_subtotal' is numeric and ≥ 200
   - Check for store-brand items via exact product branding
   - Validate 'order_day' against 'Saturday'/'Sunday' explicitly
   - Confirm 'order_channel' is exactly 'App' or 'Website' (case-sensitive)
4. **Default Rule**: If all conditions fail, automatically select 'No promotion'.

## References
Consult a linked note when its description applies to the order.
