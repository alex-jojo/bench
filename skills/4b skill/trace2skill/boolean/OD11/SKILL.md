---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Evaluate conditions in order (a, b, c, d, e, f). For each condition, check if the fact is true.
2. Apply the first true condition's promotion. If all are false, use the default 'No promotion'.

## Store Evidence
Use the observations recorded for this store to guide the choice.

1. Evaluate conditions in order: first check (a AND b AND c) → 'Double points' (first order, member, app). If false, check (d AND e) → 'CNY 20 off' (subtotal ≥200 and store-brand item). If false, check f → 'Free shipping' (Saturday/Sunday). Default: 'No promotion' if none apply.
2. Confirm each fact (a, b, c, d, e, f) is used exactly once in conditions.
3. Validate condition truthfulness sequentially before selecting the first true one.
4. Check conditions sequentially and avoid inferred combinations (e.g., 'Saturday/Sunday' alone triggers 'Free shipping', not combined with other facts).

## References
Consult a linked note when its description applies to the order.
