---
name: OD-od02-h10
description: |
  Applies "CNY 20 off" promotion when subtotal meets threshold and condition is evaluated first.
---

# OD-od02-h10: CNY 20 off Promotion Rule

## Purpose
Applies the "CNY 20 off" promotion when the order subtotal meets the CNY 200 threshold and this condition is evaluated before other competing conditions.

## When to Use
When determining promotions for orders with a subtotal of at least CNY 200, and this condition is prioritized in the evaluation sequence.

## Inputs / Expected Context
- Order subtotal (d) ≥ CNY 200
- Condition evaluation order where d is checked before other conditions (e.g., weekend status f)

## Workflow
1. [reuse skill: Condition-Evaluation-Logic | when: d is true and evaluated first | provides: promotion decision]
2. If the evaluation confirms d is the first true condition, apply "CNY 20 off" promotion.
3. If d is not met or overridden by higher-priority conditions, defer to other promotion rules.

## Verification
Confirm "CNY 20 off" is applied when d = true and no higher-priority condition (e.g., f) is met first.

## Constraints / Guardrails
- Requires d to be the first condition in the evaluation sequence.
- Cannot apply promotion if d is false or another condition is met earlier.
- Assumes other conditions (a, b, c, e, f) are evaluated in separate rules.

## Output
Promotion label: "CNY 20 off" if d is the first true condition, otherwise defer to other rules.
