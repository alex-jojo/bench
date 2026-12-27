---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

## Store Evidence
Use the observations recorded for this store to guide the choice.

1. Evaluate conditions in strict order: a → b → c → d → e → f. Check each condition sequentially, using all six facts exactly once.
2. Map first true condition to its promotion:
   - a (first order): Double points
   - b (Member): CNY 20 off
   - c (app): Free shipping
   - d (subtotal ≥ CNY 200): CNY 20 off
   - e (store-brand): Double points
   - f (Saturday/Sunday): Free shipping
3. If all conditions false, apply default: No promotion

## References
Consult a linked note when its description applies to the order.
