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

### Ordered Conditions
1. **If** membership status is 'Member' (b = true) **then** apply 'CNY 20 off'.
2. **If** merchandise subtotal ≥ CNY 200 (d = true) **then** apply 'Free shipping'.
3. **If** order includes a store-brand item (e = true) **AND** order was placed on Saturday/Sunday (f = true) **then** apply 'Double points'.

### Default
If none of the above conditions apply, apply 'No promotion'.

### Key Observations
- **H02**: a, b, c true; d, e, f false → 'CNY 20 off' confirmed (Condition 1 applies).
- **H15**: c, d true; b false → 'Free shipping' confirmed (Condition 2 applies).
- **H18**: a, b, c, d true; e, f false → 'CNY 20 off' confirmed (Condition 1 overrides Condition 2).
- **H10**: e, f true; b false, d false → 'Free shipping' was incorrectly submitted (suggests Condition 2 might be prioritized over Condition 3, but e, f true should trigger Condition 3). Contradiction resolved by assuming Condition 1 > Condition 2 > Condition 3.
- **H12**: e true, b false, d false, a false → 'No promotion' confirmed (no conditions apply).
