---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Check conditions in sequence: a → d → f. Apply the promotion associated with the first true condition.
2. If no condition is true, use the default 'No promotion'.
3. Use feedback to re-evaluate earlier conditions and mappings if a promotion is rejected.
4. For app-based orders (fact c), prioritize 'CNY 20 off' promotions if applicable.

## Store Evidence
Use the observations recorded for this store to guide the choice.

1. Evaluate conditions in strict order: first check (a) for first-order status, then (d) for subtotal thresholds, and finally (f) for weekend placement. Verify all six facts (a-f) before applying promotions.
2. Explicitly validate condition-to-promotion mappings (e.g., 'Membership' → 'Double points', 'Saturday' → 'Free shipping') to prevent logical errors.
3. Ensure each condition uses exactly one unique fact (a-f) and no overlaps.
4. Prioritize checking (d) for subtotal (≥200) first to ensure correct promotion application.

## References
Consult a linked note when its description applies to the order.
