---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---
## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

## Store Evidence
Use the observations recorded for this store to guide the choice.

## Rules
- If the order was placed on Saturday/Sunday (f), includes a store-brand item (e), or was placed through the app (c), apply 'Free shipping'.
- Otherwise, apply 'No promotion'.

## Key Observations
- Trace OD03/H11 confirms f triggers 'Free shipping' when true.
- Trace OD03/H19 confirms c and e both trigger 'Free shipping' when true, with e being the second condition.
- Trace OD03/H04 confirms (c AND d) maps to 'CNY 20 off' when true.
- Trace OD03/H15 shows (b AND e) triggers 'Free shipping' as the second condition.
- Trace OD03/H14 shows e being true leads to 'Double points', but 'No promotion' was incorrect.
