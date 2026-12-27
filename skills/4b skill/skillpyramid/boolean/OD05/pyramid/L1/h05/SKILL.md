---
name: OD-od05-h05
description: |
  Applies "Free shipping" promotion when order is placed on Saturday (f = true), delegating to the dedicated weekend shipping skill.
---

# OD-od05-h05

## Purpose
Applies "Free shipping" promotion for weekend orders by reusing the dedicated weekend shipping logic.

## When to Use
When the order is placed on Saturday (f = true) and no other promotion conditions are met.

## Inputs / Expected Context
- f: Order placed on Saturday or Sunday (true/false)
- Other conditions (a, b, c, d, e) for alternative promotion evaluation

## Workflow
1. [reuse skill: free-shipping-on-weekend | when: f = true | provides: Free shipping]
2. If the reuse operation succeeds, apply "Free shipping" promotion.
3. If f = false, evaluate subsequent conditions for alternative promotions.

## Verification
Confirm f = true for weekend orders and that the reuse reference correctly triggers "Free shipping" promotion.

## Constraints / Guardrails
- Only activates when f = true; does not interfere with other promotion conditions.
- Assumes f is accurately evaluated as true for weekend orders.

## Output
"Free shipping" promotion applied when order is placed on Saturday (f = true), with delegated logic from the dedicated weekend shipping skill.
