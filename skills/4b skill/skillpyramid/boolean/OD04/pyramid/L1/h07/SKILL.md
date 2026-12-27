---
name: OD-od04-h07
description: |
  Applies the appropriate promotion based on the first true condition among a, d, e, f, etc.
---

# Check Order Promotion

## Purpose
Determine the applicable promotion based on the first true condition among the specified factors.

## When to Use
When evaluating the order for promotion eligibility, check the first true condition (a, d, e, f, etc.) and apply the corresponding promotion.

## Inputs / Expected Context
- `a`: Boolean indicating if the customer is a first-time orderer (prior_completed_orders = 0).
- `b`: Boolean indicating membership status.
- `c`: Boolean indicating order placement via app.
- `d`: Boolean indicating subtotal ≥ CNY 200.
- `e`: Boolean indicating store-brand item.
- `f`: Boolean indicating order placed on Saturday/Sunday.

## Workflow
1. [reuse skill: check-first-order-for-double-points | when: a = true | provides: "Double points" promotion]
2. If the first condition (a) is false, evaluate the next condition (d and e). If both are true, apply "CNY 20 off".
3. If the first two conditions are false, check if the order was placed on Saturday/Sunday (f). If true, apply "Free shipping".
4. If none of the conditions are true, apply the default "No promotion".

## Verification
Confirm the promotion matches the first true condition. Validate that "Double points" is applied when a = true, and other promotions are applied based on subsequent conditions.

## Constraints / Guardrails
- Only apply "Double points" when a = true.
- "CNY 20 off" applies when d and e are both true.
- "Free shipping" applies when f is true and no other conditions are met.
- Default "No promotion" applies when none of the conditions are true.

## Output
The promotion applied based on the first true condition among a, d, e, f, or the default.
