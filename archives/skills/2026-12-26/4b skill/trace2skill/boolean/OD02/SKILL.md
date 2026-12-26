---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Confirm first-order (a) or membership (b) status first.
2. Check app usage (c) and day (f) after membership/channel validation.
3. Validate subtotal (d) and store-brand item (e) last.
4. Always fallback to 'No promotion' when no conditions apply.

## Store Evidence
Use the observations recorded for this store to guide the choice.

1. Evaluate conditions in strict sequence: a → b → c → d → e → f. Apply the first true condition immediately. Verify all six facts (a, b, c, d, e, f) explicitly.
2. Membership status (b) and channel (c) are high-priority triggers. Check them before subtotal/day (d/f).
3. Use 'No promotion' as default only when all conditions are false.
4. Ensure each fact (a-f) is used exactly once across the three conditions.
5. Prioritize weekend placements (f) and store-brand items (e) for 'Free shipping' and 'CNY 20 off' promotions.

## References
Consult a linked note when its description applies to the order.
