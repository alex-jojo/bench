---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---
## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

## Store Evidence
Use the observations recorded for this store to guide the choice.

## Rules
- If (a AND f) is true, apply "Double points".
- If (b AND f) is true, apply "Double points".
- If (c AND f) is true, apply "Double points".
- If none of the above are true, check d:
  - If d is true, apply "CNY 20 off".
  - Else, apply "No promotion".
