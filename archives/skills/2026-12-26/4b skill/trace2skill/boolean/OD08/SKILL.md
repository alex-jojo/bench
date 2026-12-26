---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

## Store Evidence
Use the observations recorded for this store to guide the choice.

1. **Strict condition evaluation order**: Check a (first order) → b (membership) → c (app) → d (subtotal ≥ CNY 200) → e (store-brand item) → f (weekend). Apply the first true condition; use 'No promotion' if none apply.
2. **Promotion mapping**: d → 'CNY 20 off', b → 'Double points', f → 'Free shipping'. Default is 'No promotion' if none apply.
3. **Store-brand item verification**: Explicitly check 'Includes a store-brand item' to trigger 'Free shipping' condition. Re-examine product_brands for exact matches.
4. **Membership status handling**: Treat 'Member' as valid for condition b; 'Regular customer' invalidates it.
5. **First-order priority**: a (first order) triggers 'No promotion' unless overridden by other conditions.

## References
Consult a linked note when its description applies to the order.
