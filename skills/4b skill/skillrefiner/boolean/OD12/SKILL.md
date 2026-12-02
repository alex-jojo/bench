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
1. If a (first order) is true → "Double points"
2. Else if (b OR d) is true → "CNY 20 off"
3. Else if (c AND e) is true → "Free shipping"
4. Else → "No promotion"
```