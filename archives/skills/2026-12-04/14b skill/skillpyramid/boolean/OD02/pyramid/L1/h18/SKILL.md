---
name: od-od02-h18
description: |
  **Skill for Instance H18** with reusable subtotal check
---

# Skill for Instance H18

## Purpose
Determine the correct promotion for orders meeting specific conditions, prioritizing "Double points" when applicable

## When to Use
When evaluating promotion eligibility for instance H18, specifically when checking conditions involving first orders and subtotal thresholds

## Inputs / Expected Context
- Order status (prior orders count)
- Merchandise subtotal (before discounts and shipping)
- Presence of store-brand items
- Order placement channel and day

## Workflow
1. [reuse skill: check-subtotal-for-cny20-off | when: evaluating promotion conditions | provides: boolean for CNY 20 off eligibility]
2. If the order is the customer's first order (a = true) and the subtotal check returns true (d = true), apply "Double points" promotion
3. If the order contains a store-brand item (e = true) but does not meet weekend (f) or app channel (c) conditions, reject "Free shipping" as incorrect
4. If conditions for "CNY 20 off" are met, apply that promotion instead of "Double points" if applicable

## Verification
Confirm:
- First order status (a) is correctly identified
- Subtotal check via [reuse skill] accurately reflects d's truth value
- "Free shipping" is only considered when c or f conditions are explicitly true
- "Double points" is prioritized over other promotions when a and d are both true

## Constraints / Guardrails
- Only applies to instance H18
- Does not assume "Free shipping" eligibility without explicit c or f conditions
- Maintains priority of "Double points" when a and d are both true
- Respects the shared subtotal check's constraints about excluding shipping and discounts

## Output
Applicable promotion for the order based on instance H18's specific condition hierarchy
