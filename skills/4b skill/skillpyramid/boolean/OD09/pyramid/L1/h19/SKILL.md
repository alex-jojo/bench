---
name: OD-od09-h19
description: |
  Applies "Double points" promotion when the merchandise subtotal is at least CNY 200 (d), unless another condition (e.g., first order, app, or store-brand item) is true first.
---

# Double Points Subtotal Threshold

## Purpose
Applies "Double points" promotion when the merchandise subtotal is at least CNY 200 (d), unless another condition (e.g., first order, app, or store-brand item) is true first.

## When to Use
When evaluating promotions, check if the merchandise subtotal (d) meets the threshold, unless a higher-priority condition (like first order, app, or store-brand item) is true first.

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App order
- d: Subtotal ≥ CNY 200
- e: Store-brand item
- f: Weekend order

## Workflow
1. [reuse skill: cny-20-off-first-condition | when: a = true, c = true, d = true | provides: "CNY 20 off" promotion]
2. If the above skill does not apply, check if the merchandise subtotal (d) is at least CNY 200.
3. If d is true and no higher-priority condition is met, apply "Double points" promotion.

## Verification
Confirm the promotion is "Double points" by checking:
- d = true
- No higher-priority condition (like a = true, c = true, or e = true) is evaluated first

## Constraints / Guardrails
- Only applies when d = true and no higher-priority condition is met
- Overrides other promotions if this condition is first
- Does not apply if other conditions are evaluated first

## Output
"Double points" promotion applies when the merchandise subtotal is at least CNY 200 (d), unless a higher-priority condition is true first.
