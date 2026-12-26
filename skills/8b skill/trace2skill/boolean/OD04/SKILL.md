---
name: checkout-promotion
description: Choose the promotion applied by a store to the current order.
---

## Checkout Procedure
Read the order and select one of the available checkout options. Return its exact text.

1. Extract all six facts (a-f) from the order data
2. Evaluate conditions sequentially: a → b → c → d → e → f. Apply first true condition's promotion
3. Check e (store-brand item) early as it triggers 'Double points' independently
4. If all conditions false, use default 'No promotion'
5. Revalidate boolean flags and ensure no fact misinterpretation

## Store Evidence
Use the observations recorded for this store to guide the choice.

### Condition Evaluation & Promotion Mapping
Evaluate conditions in this strict order: a → b → c → d → e → f. The first true condition determines the promotion:
- **a** (first order) → 'Double points'
- **b** (member) → 'CNY 20 off'
- **c** (app order) → 'Free shipping'
- **d** (subtotal ≥ CNY 200) → 'CNY 20 off'
- **e** (store-brand item) → 'Double points'
- **f** (weekend) → 'CNY 20 off'

### Fact Verification Rules
1. Confirm boolean flags directly from data: 'prior_completed_orders': 0 = a, 'membership_status' = 'Member' = b
2. Validate store-brand items via exact product brand matches
3. Check weekend dates against calendar data
4. Ensure subtotal calculations exclude discounts/shipping
5. Flag conflicting phrases like 'third-party brands only' to invalidate e

## References
Consult a linked note when its description applies to the order.
