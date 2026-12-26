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

### Promotion Logic
1. Check if condition a (first order) is true: apply 'Double points'.
2. Else, check if condition b (member status) is true: apply 'CNY 20 off'.
3. Else, check if condition d (subtotal ≥ CNY 200) is true: apply 'Free shipping'.
4. Else, apply 'No promotion'.
```