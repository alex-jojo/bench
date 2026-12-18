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
- **Condition 1**: If `a` (first order) **and** `b` (member) are true → **Double points**.
- **Condition 2**: If `f` (Saturday/Sunday) is true → **Free shipping**.
- **Condition 3**: If `d` (subtotal ≥200) **or** `e` (store-brand item) is true → **Free shipping**.
- **Default**: If none of the above conditions are met → **No promotion**.

