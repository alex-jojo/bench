---
name: OD-od04-h17
description: |
  Determines the promotion based on order conditions and defaults.
---

# Determine Promotion Based on Order Conditions

## Purpose
Applies promotions based on specific order conditions and defaults when no conditions are met.

## When to Use
When evaluating promotions for an order based on customer attributes and order details.

## Inputs / Expected Context
- `a`: Boolean indicating if the customer is a first-time orderer (prior_completed_orders = 0).
- `b`: Membership status ("Member").
- `c`: Boolean indicating if the order was placed through the app.
- `d`: Boolean indicating if the merchandise subtotal is ≥ CNY 200.
- `e`: Boolean indicating if the order includes a store-brand item.
- `f`: Boolean indicating if the order was placed on Saturday or Sunday.

## Workflow
1. [reuse skill: check-first-order-for-double-points | when: a = true | provides: "Double points" promotion]
2. If the above condition is false, check (c AND e) → "CNY 20 off".
3. If the above condition is false, check (d AND f) → "Free shipping".
4. If all conditions are false, apply "No promotion".

## Verification
Confirm the promotion is "Double points" when a = true. Validate that "CNY 20 off" and "Free shipping" conditions are evaluated sequentially. Ensure the default "No promotion" is applied when no conditions are met.

## Constraints / Guardrails
- Only the first true condition overrides the default.
- The check-first-order-for-double-points skill must correctly identify first-time orderers (a = true).
- Other conditions (b, c, d, e, f) are handled by separate skills.

## Output
"Double points", "CNY 20 off", "Free shipping", or "No promotion" based on order conditions.
