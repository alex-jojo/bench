---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Check if condition a is true. If so, apply 'Double points'.
2. Else, check if condition d is true. If so, apply 'CNY 20 off'.
3. Else, check if condition e is true. If so, apply 'Free shipping'.
4. Else, apply 'No promotion'.
5. If the submitted label is confirmed correct by feedback, use it. Otherwise, evaluate the conditions in order and apply the first true condition, or use the default.

## Store Evidence
Use the observations recorded for this store to guide the choice.

1. **Condition Order**: Evaluate conditions in strict sequence: a (first order), then d (subtotal ≥ CNY 200), then e (store-brand item). Apply the first true condition. If none are true, apply default (f). Verify all six facts (a-f) are uniquely assigned across conditions.
2. **Membership Validation**: 'Member' status applies only if the customer is a 'Member' (not 'Regular customer').

## References
Consult a linked note when its description applies to the order.
