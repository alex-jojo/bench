---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Check conditions in order: first condition (a AND c), then second condition (b OR d), then third condition (e AND f). Apply the first true condition's promotion.
2. If none are true, apply default promotion 'No promotion'.

## Store Evidence
Use the observations recorded for this store to guide the choice.

1. Evaluate conditions in strict order: first check a (first order) and c (app), then d (subtotal ≥ CNY 200), then e (store-brand) or f (Saturday/Sunday). Apply the first true condition.
2. Verify each fact (a-f) is used exactly once across conditions to avoid conflicts.
3. For condition a, check first-order status (a) and membership (b) as they may trigger 'Double points'.
4. For condition d, confirm subtotal meets CNY 200 threshold.
5. For condition e/f, ensure store-brand (e) or Saturday (f) is true.
6. Verify membership status (b) is false if customer is 'Regular customer'.

## References
Consult a linked note when its description applies to the order.
