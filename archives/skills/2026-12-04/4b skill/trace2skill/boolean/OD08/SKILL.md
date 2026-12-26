---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Check if condition (f) is true → apply "Free shipping". 2. Else check (d and e) → apply "CNY 20 off". 3. Else check (b and c) → apply "Double points". 4. Else use "No promotion" as default.

## Store Evidence
Evaluate conditions in this order: 1. **Saturday/Sunday (f)** → 'Free shipping'; 2. **Subtotal (d) and Store-brand item (e)** → 'CNY 20 off'; 3. **Membership (b) and App (c)** → 'Double points'. Use the first true condition; default is 'No promotion'.

## References
Consult a linked note when its description applies to the order.
