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
- If (b is true) → "Double points".
- Else if (c and e) → "Double points".
- Else if (d or f) → "CNY 20 off".
- Else "No promotion".

## key_observations
- "OD09/H06": c and e are true, but the correct label was "CNY 20 off".
- "OD09/H18": b and c are true, but the correct label was "Double points".
- "OD09/H08": d and f are true, leading to "CNY 20 off".
- "OD09/H13": e and f are true, leading to "CNY 20 off".
- "OD09/H14": e and d are true, leading to "CNY 20 off".

