---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Evaluate conditions in the exact order provided (a, b, c, d, e, f). 2. For each condition, check all relevant facts explicitly (e.g., e and f require verifying both). 3. Apply the first true condition's promotion. 4. If all conditions are false, use the default promotion.

## Store Evidence
Use the observations recorded for this store to guide the choice.

1. Always check order_day (f) first: Saturday/Sunday triggers 'Free shipping' regardless of other conditions.
2. Verify condition order: a → b → c → d → e → f sequentially. Check each fact against the conditions in this order.
3. Confirm order_channel value exactly (e.g., 'App' vs. 'Website') before app-specific promotions.
4. Ensure 'CNY 20 off' applies only to d (subtotal ≥ CNY 200), not e (store-brand item).
5. Validate all relevant facts before applying promotions to avoid misassignment.

Conditions are evaluated in order:
- (a AND d) → "CNY 20 off"
- (b AND e) → "Double points"
- (c AND f) → "Free shipping"
Default: "No promotion"

## References
Consult a linked note when its description applies to the order.
