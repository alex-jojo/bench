---
name: OD-od04-h18
description: |
  Applies "Double points" promotion when the customer is a first-time orderer, leveraging a reusable check-first-order logic.
---

# OD-od04-h18: First Order Double Points Promotion

## Purpose
Applies "Double points" promotion when the customer is a first-time orderer, leveraging a reusable check-first-order logic.

## When to Use
When the customer's order is a first-time order (a = true) and no other conditions (b, c, d, e, f) are met.

## Inputs / Expected Context
- `a`: Boolean indicating if the customer is a first-time orderer (prior_completed_orders = 0).
- `b`: Membership status (Member or Regular customer).
- `c`: Order placed via app.
- `d`: Subtotal ≥ CNY 200.
- `e`: Store-brand item included.
- `f`: Order placed on Saturday/Sunday.

## Workflow
1. Check if the customer is a first-time orderer (a = true).
2. [reuse skill: check-first-order-for-double-points | when: a = true | provides: "Double points" promotion]
3. If a = true, apply "Double points" promotion.
4. If a = false, delegate to other conditions or default "No promotion".

## Verification
Confirm "Double points" is applied when a = true. Validate that the reuse reference correctly delegates to the check-first-order-for-double-points skill when a is true.

## Constraints / Guardrails
- Only applies when a = true.
- Does not evaluate other conditions (b, c, d, e, f) as they are handled by separate skills.
- Ensures "Free shipping" is not applied for first-time orders.

## Output
"Double points" promotion if a = true; otherwise, "No promotion" as default.
