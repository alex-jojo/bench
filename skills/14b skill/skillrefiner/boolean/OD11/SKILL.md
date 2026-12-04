---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.

## Checkout Procedure
1. Evaluate conditions in strict order: Condition 1 → Condition 2 → Condition 3.
2. If a condition is met, apply its corresponding promotion immediately.
3. If none of the three conditions are met, apply the default promotion.

## Store Evidence
- **Condition 1**: (c OR f) → 'Free shipping' (Applicable if order placed via app OR on weekend)
- **Condition 2**: (d AND e) → 'CNY 20 off' (Applicable if subtotal ≥ CNY 200 AND includes store-brand item)
- **Condition 3**: (a AND b) → 'Double points' (Applicable if first order AND customer is a Member)

## References
- Default promotion: 'No promotion' (applied only when all conditions are false)
- Explicit priority: Conditions must be evaluated in the defined order; later conditions do not override earlier ones.
- Fact usage: Each of the six facts (a-f) occurs exactly once across conditions.
