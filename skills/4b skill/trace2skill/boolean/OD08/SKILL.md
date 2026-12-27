---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Validate all order fields (a-f) against their definitions
2. Evaluate conditions in order (f→b, d/e, a/c)
3. Apply first true condition's promotion
4. If all false, select 'No promotion' as default

## Store Evidence
Use the observations recorded for this store to guide the choice.

Evaluate conditions in order:
1. If (f: Saturday/Sunday AND b: Member) → 'CNY 20 off'
2. If (d: subtotal ≥ CNY 200 OR e: store-brand item) → 'Free shipping'
3. If (a: first order AND c: app) → 'Double points'
Default: 'No promotion' if none apply
- Verify all order fields (a-f) before condition evaluation
- Ensure each condition uses distinct facts (a-f) without overlap

## References
Consult a linked note when its description applies to the order.
