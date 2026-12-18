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
- **Condition 1**: `a OR b` → Apply "CNY 20 off".
- **Condition 2**: `c AND d` → Apply "CNY 20 off".
- **Condition 3**: `e OR f` → Apply "CNY 20 off".
- **Default**: If none of the above conditions are met, apply "No promotion".

