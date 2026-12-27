---
name: OD-od04-h01
description: |
  Determines the promotion based on first-order status and other conditions.
---

# OD-od04-h01: First Order Promotion Checker

## Purpose
Applies "Double points" promotion if the customer is a first-time orderer, otherwise checks other conditions.

## When to Use
When evaluating promotions for an order, prioritizing first-order status (a) and other specified conditions.

## Inputs / Expected Context
- `a`: Boolean indicating if the customer is a first-time orderer (prior_completed_orders = 0)
- `b`: Membership status ("Member" or "Regular customer")
- `c`: Order channel ("App" or "Website")
- `d`: Subtotal (CNY amount)
- `e`: Store-brand item inclusion
- `f`: Order day (Saturday/Sunday)

## Workflow
1. [reuse skill: check-first-order-for-double-points | when: a = true | provides: "Double points" promotion]
2. If a is false, evaluate subsequent conditions (b, c, d, e, f) in order.
3. Apply the first true condition's promotion or default to "No promotion".

## Verification
Confirm "Double points" is applied when a = true. Validate that other conditions (b, c, d, e, f) are evaluated only when a is false.

## Constraints / Guardrails
- Only applies "Double points" when a = true.
- Does not override other conditions when a is false.
- Assumes check-first-order-for-double-points skill correctly handles its trigger.

## Output
"Double points" promotion if a = true; otherwise, result from subsequent condition checks or "No promotion".
