---
name: OD-od04-h06
description: |
  Determines the promotion based on order conditions, delegating first-order checks to a reusable skill.
---

# Order Promotion Decision

## Purpose
Applies the appropriate promotion based on order conditions, using a reusable first-order check skill.

## When to Use
When evaluating promotions for an order, prioritizing first-order status (a) before other conditions.

## Inputs / Expected Context
- `a`: Boolean indicating if the customer is a first-time orderer (prior_completed_orders = 0)
- `b`: Membership status ("Member" or "Regular customer")
- `c`: Order placed via app (true/false)
- `d`: Subtotal ≥ CNY 200
- `e`: Order includes store-brand item
- `f`: Order placed on Saturday/Sunday

## Workflow
1. Check if the customer is a first-time orderer (a = true).
2. [reuse skill: check-first-order-for-double-points | when: a = true | provides: "Double points" promotion]
3. If false, evaluate `b and c` for "CNY 20 off", then `d and e and f` for "Free shipping".
4. If all conditions fail, default to "No promotion".

## Verification
Confirm the promotion is "Double points" when a = true. Validate that the reuse reference correctly delegates to the specialized skill for first-order checks.

## Constraints / Guardrails
- Only applicable when a = true; other conditions are evaluated only if a is false.
- The reuse reference ensures consistent handling of first-order promotions across skills.
- Does not override other conditions when a is false.

## Output
"Double points" if a = true; otherwise, evaluates subsequent conditions or defaults to "No promotion".
