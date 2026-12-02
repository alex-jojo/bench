```markdown
---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Evaluate conditions in strict sequence: (a AND e) → (c AND d AND f) → (b). Apply the first true condition's promotion (Double points → CNY 20 off → Free shipping). If all are false, use default 'No promotion'.

## Store Evidence
Use observations to validate facts a-f. For 'CNY 20 off', explicitly confirm d (subtotal ≥ CNY 200) is true before applying.

## References
- Condition 1: (a AND e) → 'Double points'
- Condition 2: (c AND d AND f) → 'CNY 20 off'
- Condition 3: (b) → 'Free shipping'
- Default: 'No promotion' (if all three conditions are explicitly false)
```