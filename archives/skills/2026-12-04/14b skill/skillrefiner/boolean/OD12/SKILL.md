```markdown
---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Evaluate conditions in sequence: 1) If (b) Membership status is "Member", apply "CNY 20 off"; 2) If (d) merchandise subtotal ≥ CNY 200 AND (c) order placed via app, apply "CNY 20 off"; 3) If (e) store-brand item AND (f) order placed on weekend, apply "Free shipping". If none apply, use default "No promotion".

## Store Evidence
- Prioritize membership status (b) as the highest priority condition for "CNY 20 off".
- Confirm "CNY 20 off" applies when (d) subtotal ≥ CNY 200, regardless of other factors.
- Apply "Free shipping" only when both (e) and (f) are true.

## References
- Use explicit condition order: (b) → (d AND c) → (e AND f). No promotion if all are false.
```