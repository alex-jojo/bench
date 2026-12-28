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

### Rules
- If (b AND c) then 'CNY 20 off'
- If (c AND f) then 'Free shipping'
- If (e AND f) then 'Double points'
- Else 'No promotion'

### key_observations
- Trace OD07/H01: b AND c → 'CNY 20 off'
- Trace OD07/H03: e AND f → 'CNY 20 off'
- Trace OD07/H10: a AND b → 'Double points'
- Trace OD07/H13: b AND f → 'Double points'
- Trace OD07/H15: c AND f → 'Free shipping'
- Trace OD07/H18: b AND d → 'Free shipping'
- Trace OD07/H20: d → 'CNY 20 off'

