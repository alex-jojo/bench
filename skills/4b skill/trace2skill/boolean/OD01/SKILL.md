---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

## Store Evidence
Use the observations recorded for this store to guide the choice.

1. Evaluate conditions in strict order:
   - First check if the order was placed on Saturday or Sunday (fact f) → 'Free shipping'.
   - If not, check if the merchandise subtotal (fact d) is at least CNY 200 and the order includes a store-brand item (fact e) → 'CNY 20 off'.
   - If not, check if this is the customer's first order (fact a) and the membership status is 'Member' (fact b) and the order was placed through the app (fact c) → 'Double points'.
   - Default: 'No promotion'.

2. Verify all facts exactly as recorded:
   - Confirm order day is explicitly 'Saturday' or 'Sunday' (fact f)
   - Check membership status is exactly 'Member' (fact b)
   - Confirm order channel is 'App' (fact c)
   - Ensure merchandise subtotal is at least CNY 200 (fact d)
   - Confirm order includes a store-brand item (fact e)
   - Ensure this is the customer's first order (fact a)

3. Avoid assumptions: Do not infer facts from other data (e.g., do not assume 'Wednesday' is a weekend).

## References
Consult a linked note when its description applies to the order.
