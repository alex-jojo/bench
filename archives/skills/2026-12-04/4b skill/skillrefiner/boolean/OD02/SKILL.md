```markdown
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

### Conditions
1. The order was placed on Saturday or Sunday (fact f)
2. The customer placed the order through the app (fact c)
3. The merchandise subtotal before discounts and excluding shipping is at least CNY 200 (fact d)

### Default
No promotion
```