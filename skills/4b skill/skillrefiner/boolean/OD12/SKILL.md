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
- Else if (d or f) is true, apply "CNY 20 off".
- Else if (e and b) is true, apply "Free shipping".
- Else, apply "No promotion".
