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
- **Condition 1**: `a AND b` → **Double points** (OD02/H06)
- **Condition 2**: `d AND e` → **CNY 20 off** (OD02/H01)
- **Condition 3**: `c OR f` → **Free shipping** (OD02/H02)
- **Default**: **No promotion** (OD02/H08)

## Priority Order
1. `a AND b` (first order + member) > 2. `d AND e` (subtotal ≥200 + store-brand) > 3. `c OR f` (app or weekend)

## Key Observations
- **OD02/H09**: `c AND d` triggers **Double points** (conflict resolved by prioritizing `c` in Condition 3)
- **OD02/H10**: `d` triggers **CNY 20 off** (Condition 2 overrides Condition 3)
- **OD02/H12**: `e AND f` triggers **Double points** (conflict resolved by mapping `e` to Condition 2)
- **OD02/H16**: `a` triggers **Double points** (Condition 1 overrides other conditions)

