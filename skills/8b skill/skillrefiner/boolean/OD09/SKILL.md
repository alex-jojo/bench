---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---
## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

## Store Evidence
Use the observations recorded for this store to guide the choice.

## Rules
- **Condition 1**: If `a` (first order) OR `b` (member) OR `c` (app) is true → **Double points**.
- **Condition 2**: If `d` (subtotal ≥200) is true → **CNY 20 off**.
- **Condition 3**: If `e` (store-brand) OR `f` (Saturday/Sunday) is true → **Free shipping**.
- **Default**: If all conditions are false → **No promotion**.

