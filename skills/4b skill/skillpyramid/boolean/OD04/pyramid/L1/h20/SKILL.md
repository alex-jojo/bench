---
name: OD-od04-h20
description: |
  Applies "Free shipping" promotion when the customer is a first-time orderer (a) and the order was placed on Saturday (f).
---

# Check First Order and Saturday for Free Shipping

## Purpose
Identifies if the customer is a first-time orderer and the order was placed on Saturday, applying "Free shipping" promotion.

## When to Use
When the customer is a first-time orderer (a = true) and the order was placed on Saturday (f = true).

## Inputs / Expected Context
- `a`: Boolean indicating if the customer is a first-time orderer (prior_completed_orders = 0).
- `f`: Boolean indicating if the order was placed on Saturday (order_day = "Saturday").

## Workflow
1. Check if the customer is a first-time orderer (a = true).
2. Check if the order was placed on Saturday (f = true).
3. If both conditions are true, apply the "Free shipping" promotion.
4. [reuse skill: check-first-order-for-double-points | when: a = true | provides: "Double points"].
5. If the first condition (a and f) is false, evaluate subsequent conditions or default.

## Verification
Confirm the promotion is "Free shipping" when both a = true and f = true. Validate that the check-first-order-for-double-points is correctly referenced for a = true cases.

## Constraints / Guardrails
- Only applicable when a = true and f = true.
- Does not consider other conditions (b, c, d, e) as they are handled by separate skills.
- The check-first-order-for-double-points is a separate condition for "Double points" when a = true.

## Output
"Free shipping" promotion if the customer is a first-time orderer (a = true) and the order was placed on Saturday (f = true).
