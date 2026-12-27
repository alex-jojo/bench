---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

Check conditions in order a, b, c, d, e, f. Apply the first true condition; if none are true, default to "No promotion".

## Store Evidence
Use the observations recorded for this store to guide the choice.

Evaluate conditions in order:
1. If (c and f) → "CNY 20 off"
2. If (d and e) → "Free shipping"
3. If (a and b) → "Double points"
Default: "No promotion"

Verify all six facts (a-f) for truth value. For "Free shipping", confirm store-brand item (e) and weekend day (f). For "Double points", check first order (a) and membership (b).

[-] product-verification.md## References
Consult a linked note when its description applies to the order.


product-verification.md## References

[-] product-verification: Guide for accurately identifying store-brand items in orders.