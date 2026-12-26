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
1. **(a AND c AND d)** → "Double points"
   - If the customer's first order (a), placed through the app (c), and merchandise subtotal ≥ CNY 200 (d), apply double points.
2. **(c AND d)** → "Free shipping"
   - If the order was placed through the app (c) and subtotal ≥ CNY 200 (d), apply free shipping.
3. **(e OR f)** → "Free shipping"
   - If the order includes a store-brand item (e) or was placed on Saturday/Sunday (f), apply free shipping.

### Default
If none of the above conditions are met, apply "No promotion".

### Key Observations
- **OD10/H13**: (a AND c AND d) takes precedence over (c AND d), confirming the ordered evaluation.
- **OD10/H11**: (e OR f) triggers "Free shipping" when (c AND d) is false.
- **OD10/H03**: (a AND b) does not directly map to a condition; instead, (e OR f) is evaluated after (c AND d) in the ordered sequence.
- **OD10/H01**: (a, c, d, e) true but (a AND c AND d) is true, overriding (e OR f) for "Double points".
- **OD10/H06**: All conditions false (a=F, b=T, c=T, d=T, e=F, f=F) → default "No promotion".
