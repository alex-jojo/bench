---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---
## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

## Store Evidence
Use the observations recorded for this store to guide the choice.

## Rules
- If a (first order) is true, apply 'Double points'.
- Else if c (order placed through app) is true, apply 'Double points'.
- Else if d (merchandise subtotal >= 200) is true, apply 'CNY 20 off'.
- Else apply 'No promotion'.
