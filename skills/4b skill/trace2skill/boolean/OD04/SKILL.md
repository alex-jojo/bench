---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Evaluate conditions in order: (a and b) → (c and d) → (e or f). Apply first true condition. Default if none apply.
2. Validate all order fields, especially 'prior_completed_orders', 'subtotal', and 'product_brands', to avoid misreading critical facts.
3. Never assume defaults without explicit condition failures. Cross-validate each condition against all relevant facts before applying.

## Store Evidence
Use the observations recorded for this store to guide the choice.

1. Evaluate conditions in strict order: (a and b) → (c and d) → (e or f). Apply first true condition. Default only if all are false.
2. Map conditions to promotions: (a and b) → "Double points", (c and d) → "CNY 20 off", (e or f) → "Free shipping". Default is "No promotion".
3. Validate all six facts (a-f) directly to avoid misapplication. Confirm each fact's relevance to promotion eligibility.
4. Prioritize checking store-brand items (e) first in the third condition to ensure free shipping is applied before weekend (f).

## References
Consult a linked note when its description applies to the order.
