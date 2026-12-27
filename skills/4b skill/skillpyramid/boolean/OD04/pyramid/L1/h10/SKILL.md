---
name: OD-od04-h10
description: |
  Applies "Double points" promotion when the customer is a first-time orderer by delegating to the check-first-order-for-double-points skill.
---

# OD-od04-h10

## Purpose
Applies "Double points" promotion when the customer is a first-time orderer by delegating to the check-first-order-for-double-points skill.

## When to Use
When the customer is a first-time orderer (a = true).

## Inputs / Expected Context
- `a`: Boolean indicating if the customer is a first-time orderer (prior_completed_orders = 0).

## Workflow
1. Check if the customer is a first-time orderer (a = true).
2. [reuse skill: check-first-order-for-double-points | when: a = true | provides: "Double points"]
3. If the check confirms a = true, apply "Double points" promotion.
4. If false, delegate to other conditions or default.

## Verification
Confirm the promotion is "Double points" when a = true. Validate that the check-first-order-for-double-points skill correctly identifies first-time orderers.

## Constraints / Guardrails
- Only applicable when a = true.
- Does not consider other conditions (b, c, d, e, f) as they are handled by separate skills.

## Output
"Double points" promotion if the customer is a first-time orderer.
