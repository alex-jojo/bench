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
- **Condition 1**: If `b` (membership status is 'Member') is true, select **Double points**.
- **Condition 2**: If `e` (order includes store-brand item) is true, select **Double points**.
- **Condition 3**: If `d` (merchandise subtotal ≥ 200) is true, select **CNY 20 off**.
- **Default**: If none of the above conditions are true, select **No promotion**.

