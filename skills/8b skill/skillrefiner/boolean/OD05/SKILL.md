---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---
## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

## Store Evidence
Use the observations recorded for this store to guide the choice.

## References
Consult a linked note when its description applies to the order.

## Rules
1. If **f** (Saturday/Sunday) is true, apply **Free shipping**.
2. Else if **a** (first order) is true, apply **Double points**.
3. Else if **d** (subtotal ≥ CNY 200) is true, apply **CNY 20 off**.
4. Else, apply **No promotion**.

