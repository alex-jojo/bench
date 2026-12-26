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
1. a = This is the customer's first order (zero prior completed orders).
2. d = The merchandise subtotal before discounts and excluding shipping is at least CNY 200.
3. e = The order includes a store-brand item.

### Default
No promotion
```