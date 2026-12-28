---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---
## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

## Store Evidence
Use the observations recorded for this store to guide the choice.

## Rules
- If (a and c) is true, apply "Double points".
- If (b and d) is true, apply "Double points".
- If (c and d) is true, apply "Free shipping".
- If d is true, apply "CNY 20 off".
- If (e or f) is true, apply "CNY 20 off".
- Default: "No promotion".
