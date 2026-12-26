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
1. **If d (merchandise subtotal ≥ CNY 200) is true**, apply **Free shipping** (priority 1, as confirmed in OD08/H03, H06, H14, H19).
2. **If (a AND c) OR (b AND c) OR (b AND f) OR (c AND e) is true**, apply **CNY 20 off** (confirmed in OD08/H01, H05, H10, H18).
3. **Default**: Apply **No promotion** when none of the above conditions are met (confirmed in OD08/H13, H16).

### Exceptions and Conflicts
- **Double points** is not explicitly supported by confirmed traces. Submissions of this label (e.g., OD08/H09, H15) were marked incorrect, indicating it is not a valid promotion under the current conditions.
- **Free shipping** is strictly tied to d (confirmed in OD08/H03, H06, H14, H19), overriding other conditions (e.g., OD08/H06, H19).
- **CNY 20 off** requires combinations of (a AND c), (b AND c), (b AND f), or (c AND e) (confirmed in OD08/H01, H05, H10, H18).