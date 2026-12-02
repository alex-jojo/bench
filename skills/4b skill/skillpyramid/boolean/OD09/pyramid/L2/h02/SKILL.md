---
name: OD-od09-h02
description: |
  Applies "CNY 20 off" promotion when merchandise subtotal meets the threshold, checking after higher-priority promotions like "Double points".
---

# CNY 20 Off Promotion

## Purpose
Applies "CNY 20 off" promotion when merchandise subtotal meets the threshold, checking after higher-priority promotions like "Double points".

## When to Use
When evaluating promotions, check if the merchandise subtotal (d) is ≥ CNY 200 after confirming no higher-priority promotions (e.g., "Double points") apply.

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App order
- d: Subtotal ≥ CNY 200
- e: Store-brand item
- f: Weekend order

## Workflow
1. [reuse skill: double-points-membership-first-condition | when: b = true | provides: Double points promotion]
2. [reuse skill: cny-20-off-first-condition | when: a, c, d are true and evaluated first | provides: CNY 20 off promotion]
3. If no conditions are met, default to "No promotion".

## Verification
Confirm "CNY 20 off" applies by checking:
- a = true
- c = true
- d = true
- This condition is evaluated before others in the sequence

## Constraints / Guardrails
- Only applies after higher-priority promotions (e.g., "Double points") are ruled out
- Overrides "No promotion" if a, c, d are all true and evaluated first
- Does not apply if other conditions (e.g., e, f) are evaluated first

## Output
"CNY 20 off" promotion applies when first order (a), app (c), and subtotal ≥ 200 (d) are true and evaluated first in the sequence.
