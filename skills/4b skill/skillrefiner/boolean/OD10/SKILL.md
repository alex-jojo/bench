---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---
## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

## Store Evidence
Use the observations recorded for this store to guide the choice.

## Rules
- If (d) is true, apply 'CNY 20 off'.
- Else if (f) is true, apply 'Free shipping'.
- Else if (a and c) is true, apply 'Double points'.
- Else apply 'No promotion'.

## key_observations
- OD10/H03: d is true → 'CNY 20 off'.
- OD10/H16: d is true → 'CNY 20 off'.
- OD10/H14: d is true → 'CNY 20 off'.
- OD10/H10: d is false, f is true → 'Free shipping' (but correct is 'No promotion', indicating need for refinement).
- OD10/H04: a and c true → 'Double points' (correct).