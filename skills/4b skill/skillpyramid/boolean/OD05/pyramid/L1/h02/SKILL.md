---
name: OD-od05-h02
description: |
  Determines promotion based on order conditions, with reuse of free shipping logic for weekend orders.
---

# OD-od05-h02

## Purpose
Applies promotion based on order conditions, delegating weekend shipping logic to a reusable skill.

## When to Use
When evaluating order promotions, particularly for first orders (a) and weekend placements (f).

## Inputs / Expected Context
- a: First order (true/false)
- f: Order placed on Saturday/Sunday (true/false)
- Other conditions as defined in the task

## Workflow
1. [reuse skill: free-shipping-on-weekend | when: f = true | provides: Free shipping]
2. If the above reuse is not triggered, check if a is true (first order).
3. If a is true, apply "Double points" promotion.
4. If none of the conditions are true, apply default "No promotion".

## Verification
Confirm the order's a and f values, and ensure the reuse reference correctly triggers "Free shipping" for weekend orders.

## Constraints / Guardrails
- Only applies free shipping for weekend orders (f = true).
- Prioritizes weekend conditions over first-order checks.
- Assumes f is correctly evaluated as true for weekends.

## Output
Applies "Free shipping" for weekend orders, "Double points" for first orders, or "No promotion" if no conditions are met.
