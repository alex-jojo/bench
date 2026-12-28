---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---
## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

## Store Evidence
Use the observations recorded for this store to guide the choice.

## Rules
- If the customer's first order (a) is true, apply 'Double points'.
- If the order includes a store-brand item (e) is true, apply 'Double points'.
- If the merchandise subtotal is at least CNY 200 (d) is true, apply 'CNY 20 off'.
- If the order was placed on Saturday or Sunday (f) is true, apply 'Free shipping'.
- Otherwise, apply 'No promotion'.

## Key Observations
- OD02/H11: e is true, correct label 'Double points' (overrides 'CNY 20 off').
- OD02/H07: a and d are true, correct label 'Double points' (overrides 'Free shipping').
- OD02/H10: d is true, correct label 'CNY 20 off'.
- OD02/H02: f is true, correct label 'Free shipping'.
- OD02/H15: a is true, correct label 'Double points'.
- OD02/H17: e is true, correct label 'Double points' (overrides 'No promotion').

