---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Read all order facts and confirm their truth values.
2. Check conditions in sequence (a → b → c → d → e → f), validating fact combinations against condition syntax (AND/OR).
3. Apply the first true condition; if none apply, select 'No promotion' as the default.
4. Always verify numerical thresholds (e.g., d ≥ CNY 200) and membership status before finalizing the promotion.

## Store Evidence
Use the observations recorded for this store to guide the choice.

1. Evaluate conditions in strict order: a → b → c → d → e → f. Apply first true condition; default only if all false.
2. Fact definitions: a=first order, b=member (true if 'Member'), c=app, d=subtotal ≥ CNY 200, e=store-brand, f=weekend.
3. Numerical thresholds: Verify d (subtotal ≥ CNY 200) explicitly.
4. Membership status: 'Member' is true; 'Regular customer' explicitly negates b (b is false).
5. Multi-fact conditions: (e AND f) → 'CNY 20 off'; (c AND d) → 'Free shipping'; b → 'Double points'. Default: 'No promotion'.

## References
Consult a linked note when its description applies to the order.
