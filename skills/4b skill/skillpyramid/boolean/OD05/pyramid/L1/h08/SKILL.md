---
name: OD-od05-h08
description: |
  Applies "Free shipping" promotion when order is placed on Saturday (f = true). Delegates to free-shipping-on-weekend skill for weekend order logic.
---

# OD-od05-h08

## Purpose
Applies "Free shipping" promotion for Saturday orders by delegating to a dedicated weekend logic skill.

## When to Use
When the order is placed on Saturday (f = true) and other conditions (a, b, c, d, e) are false.

## Inputs / Expected Context
- f: Order placed on Saturday or Sunday (true/false)
- a: First order status
- b: Membership status
- c: App usage
- d: Subtotal threshold
- e: Store-brand item inclusion

## Workflow
1. Check if the order day is Saturday or Sunday (f = true).
2. [reuse skill: free-shipping-on-weekend | when: f = true | provides: Free shipping]
3. If f is false, evaluate remaining conditions (a, b, c, d, e) in order.

## Verification
Confirm f is true for Saturday orders and that the reuse reference correctly triggers "Free shipping".

## Constraints / Guardrails
- Only applies to weekend orders; does not conflict with other promotions.
- Assumes f is correctly evaluated as true for weekends.
- Maintains original condition evaluation order for non-weekend cases.

## Output
"Free shipping" promotion applied when order is placed on Saturday (f = true), otherwise proceeds to evaluate other conditions.
