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
- **Condition 1**: a (first order) → label 'CNY 20 off'
- **Condition 2**: b AND c (Member + app order) → label 'Free shipping'
- **Condition 3**: d AND e AND f (subtotal ≥200 + store-brand item + weekend) → label 'Double points'
- **Default**: 'No promotion'

## Key Observations
- **OD07/H12**: a, b, c, d, f true → label 'Double points' (conflict with Condition 1)
- **OD07/H01**: a, b, c true → label 'CNY 20 off' (supports Condition 1)
- **OD07/H15**: b true → label 'Free shipping' (supports Condition 2)
- **OD07/H06**: d and f true → label 'CNY 20 off' (conflict with Condition 1)
- **OD07/H14**: e and f true → label 'Double points' incorrect (suggests Condition 3 may not apply)
- **OD07/H18**: b and e true → label 'Free shipping' (supports Condition 2)
