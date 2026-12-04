---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Evaluate conditions in strict sequence: (1) Check if a AND b → 'Double points'; (2) Check if b AND d → 'Free shipping'; (3) Check if e AND f OR d AND e → 'CNY 20 off'. Default to 'No promotion' if all false. Use explicit condition-to-promotion mappings below.

## Store Evidence
- **Condition Mapping Table**:
  - (a AND b) → 'Double points' (highest priority)
  - (b AND d) → 'Free shipping'
  - (e AND f) OR (d AND e) → 'CNY 20 off'
- **Guardrails**:
  - If e AND f are true, apply 'CNY 20 off' before considering other promotions.
  - Strictly evaluate conditions in the specified order; later conditions are ignored if an earlier one is true.

## References
- Cluster 0: First-time member orders (a AND b) always trigger 'Double points'.
- Cluster 2: Membership (b) and subtotal (d) are critical for 'Free shipping'.
- Cluster 101: Prevent incorrect 'Double points' application when e AND f are true.