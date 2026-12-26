---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Confirm the order contains exactly three conditions and one default.
2. Evaluate conditions sequentially: first check if it's a first order (a), then membership status (b), then app placement (c). If all false, proceed to subtotal (d) ≥ CNY 200, then store-brand items (e), then weekend placement (f).
3. Apply the first true condition's promotion immediately. Verify binary facts directly and numerical thresholds with explicit validation.
4. Always validate 'prior_completed_orders', 'Membership status', 'order_day', and 'product_brands' fields before condition evaluation.

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Condition Verification
1. Evaluate conditions in strict sequence: a → b → c → d → e → f. Stop at first true condition.
2. Verify:
   - 'prior_completed_orders' = 0 for condition a
   - 'Membership status' exactly matches 'Member' for condition b
   - 'order_channel' = 'app' for condition c
   - 'order_day' = Saturday/Sunday for condition f
   - Subtotal ≥ CNY 200 before evaluating store-brand items (condition e)
3. Differentiate binary facts (a, b, c, e, f) from threshold-based condition (d)
4. Map conditions to promotions: (b) → "Double points", (d) → "CNY 20 off", (e) → "Free shipping". Use default only if all conditions are false.

## References
Consult a linked note when its description applies to the order.
