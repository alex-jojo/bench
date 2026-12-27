---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Condition-Promotion Mapping
- **a (First order):** 'Double points'
- **b (Member) AND c (App):** 'CNY 20 off'
- **d (Subtotal ≥ CNY 200) AND e (Store-brand item) AND f (Weekend):** 'Free shipping'
- **Default:** 'No promotion'

### Evaluation Order
Check conditions in sequence: a → b+c → d+e+f. Apply the first true condition's promotion. If none are true, use 'No promotion'.

### Validation Rules
- Membership status (b) is true only if the customer is a 'Member'; 'Regular customer' makes this fact false.
- Subtotal (d) must be ≥ CNY 200 before discounts and shipping.
- Weekend (f) requires Saturday or Sunday.
- Each of the six facts (a-f) is used exactly once across the three conditions.

## References
Consult a linked note when its description applies to the order.
