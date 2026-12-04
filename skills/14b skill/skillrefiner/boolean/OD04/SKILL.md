---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Evaluate three ordered conditions sequentially. Apply the promotion associated with the first true condition. If all are false, apply the default promotion. Return the exact text of the selected promotion.

## Store Evidence
Conditions are defined as:
1. **Condition 1**: (a AND d) → 'CNY 20 off' (First-order AND subtotal ≥ CNY 200)
2. **Condition 2**: (e AND f) → 'Free shipping' (Store-brand item AND weekend order)
3. **Condition 3**: (b AND c) → 'Double points' (Member AND app-order)

Default: 'No promotion' if none of the above conditions are met.

## References
- Condition definitions are explicitly ordered and mutually exclusive. Overlapping facts (e.g., b + d) must trigger only the first applicable condition.
- Historical validation confirms (a AND d) → 'CNY 20 off' and (e AND f) → 'Free shipping' as reliable mappings.