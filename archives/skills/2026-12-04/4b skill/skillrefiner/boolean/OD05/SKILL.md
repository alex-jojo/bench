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

### Condition Order Enforcement
If condition a (first order) is true, apply 'Double points' promotion immediately - do not evaluate other conditions.
Else if condition c (placed via app) is true, apply 'CNY 20 off' promotion.
Else if condition d (subtotal >= 200) is true, apply 'Free shipping' promotion.
Else if condition e (store-brand item) is true, apply 'Double points' promotion.
Else if condition f (Saturday/Sunday) is true, apply 'Free shipping' promotion.
Else apply 'No promotion'.
```