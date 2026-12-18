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
- If (a OR e) is true, apply **CNY 20 off**.
- If **f** is true, apply **Free shipping**.
- If (b AND c AND d) is true, apply **Double points**.
- If none of the above, apply **No promotion**.

