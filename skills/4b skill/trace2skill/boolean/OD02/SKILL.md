---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Check conditions in sequence: e (store-brand item) → d (subtotal ≥ CNY 200) → f (weekend). 2. Apply first true condition's promotion. 3. Only use default if all conditions are false. 4. Consider all six facts for each condition.

## Store Evidence
Use the observations recorded for this store to guide the choice.

1. Evaluate conditions in strict order: e (store-brand item) → d (subtotal ≥ CNY 200) → f (weekend). Verify all six facts (a: first order, b: Member, c: App, d: subtotal ≥ 200, e: store-brand item, f: weekend) before applying any condition.
2. Map conditions to promotions: e → CNY 20 off, d → CNY 20 off, f → Free shipping. Use default 'No promotion' only if none apply.
3. Check numerical thresholds (e.g., d ≥ CNY 200) first for condition d.

## References
Consult a linked note when its description applies to the order.
