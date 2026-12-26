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
1. **(d AND e)** → **CNY 20 off** (confirmed in H01, H10, H18)
2. **(a AND b)** → **Double points** (confirmed in H06, H20)
3. **(c AND f)** → **Free shipping** (confirmed in H02, H12)

### Default
If none of the above conditions are met, apply **No promotion** (confirmed in H08).

### Key Observations
- H01, H10, H18: (d AND e) → CNY 20 off
- H02, H12: (c AND f) → Free shipping
- H06, H20: (a AND b) → Double points
- H08: All conditions false → No promotion
- H09: c AND d → Double points (conflict with current conditions, but c is used in condition 3; this case may require additional constraints or exceptions not fully resolved in the data)
