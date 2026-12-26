---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Check conditions in sequence (a-f). Apply the first valid condition. If all false, use default. Always prioritize d (subtotal) for 'CNY 20 off' and b/f (membership/day) for 'Double points' eligibility.
2. For conditions requiring multiple facts, verify all relevant facts are true before applying.
3. Only use the default if all conditions are explicitly false.

## Store Evidence
Use the observations recorded for this store to guide the choice.

1. Evaluate conditions in order: a (first order), b (membership), c (app), d (subtotal ≥ 200 CNY), e (store-brand item), f (Saturday/Sunday). Apply the first true condition's promotion. Prioritize d (subtotal) for 'CNY 20 off' and b/f (membership/day) for 'Double points' eligibility.
2. Verify all six facts (a-f) are correctly interpreted: confirm 'a' (prior_completed_orders = 0) and 'f' (order day is Saturday/Sunday).
3. Ensure each condition uses unique facts from the six given (a-f) to avoid conflicts.
4. Use exact fact values (e.g., 'Member' for b, 'store-brand' for e).

## References
Consult a linked note when its description applies to the order.
