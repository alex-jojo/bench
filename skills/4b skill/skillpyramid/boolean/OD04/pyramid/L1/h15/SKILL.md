---
name: OD-od04-h15
description: |
  Determines the promotion based on first-order status and app usage.
---

# Determine Promotion for First-Time Orders

## Purpose
Applies "Double points" promotion if the customer is a first-time orderer and used the app.

## When to Use
When the customer's order is a first-time order (a = true) and placed through the app (c = true).

## Inputs / Expected Context
- `a`: Boolean indicating if the customer is a first-time orderer (prior_completed_orders = 0).
- `c`: Boolean indicating if the order was placed through the app.

## Workflow
1. [reuse skill: check-first-order-for-double-points | when: a = true | provides: "Double points" if a is true]
2. If the check skill confirms the customer is a first-time orderer:
   a. Check if the order was placed through the app (c = true).
   b. If both conditions are true, apply "Double points" promotion.
   c. If c is false, delegate to other conditions or default.

## Verification
Confirm the promotion is "Double points" when a = true and c = true. Validate that the check skill correctly identifies first-time orderers.

## Constraints / Guardrails
- Only applies when a = true and c = true.
- Does not consider other conditions (b, c, d, e, f) as they are handled by separate skills.

## Output
"Double points" promotion if the customer is a first-time orderer and ordered via the app.
