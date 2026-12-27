---
name: OD-od04-h03
description: |
  Applies promotions based on first-order status, app usage, and weekend placement by delegating first-order checks to a specialized skill.
---

# Check First Order and Weekend Conditions

## Purpose
Applies promotions based on first-order status, app usage, and weekend placement by delegating first-order checks to a specialized skill.

## When to Use
When evaluating promotions for an order that may meet conditions a (first order), c (app order), or f (weekend).

## Inputs / Expected Context
- `a`: Boolean indicating if the customer is a first-time orderer (prior_completed_orders = 0)
- `c`: Boolean indicating if the order was placed via app
- `f`: Boolean indicating if the order was placed on Saturday/Sunday
- `d`: Subtotal before discounts (for CNY 20 off)
- `e`: Boolean indicating if the order includes a store-brand item

## Workflow
1. [reuse skill: check-first-order-for-double-points | when: a = true | provides: "Double points"]
2. If the order is placed via app (c) or on Saturday (f), apply "Free shipping" or "CNY 20 off", respectively.
3. If none of the conditions are met, apply the default "No promotion".

## Verification
Confirm the promotion is "Double points" when a = true. Validate that "Free shipping" applies to app orders and "CNY 20 off" applies to weekend orders when conditions are met. Ensure the default is used only when no conditions are satisfied.

## Constraints / Guardrails
- Only applies "Double points" when a = true
- "Free shipping" and "CNY 20 off" are only applicable when a = false
- Subtotal (d) and store-brand item (e) are only considered for CNY 20 off
- Does not override other condition-based promotions

## Output
"Double points" if a = true, "Free shipping" for app orders, "CNY 20 off" for weekend orders, or "No promotion" as default
