---
name: OD-od04-h12
description: |
  Determines the promotion based on first-order status and app usage.
---

# OD-od04-h12

## Purpose
Applies "Double points" promotion when the customer has a first order and placed it via the app.

## When to Use
When the customer is a first-time orderer (a = true) and placed the order through the app (c = true).

## Inputs / Expected Context
- `a`: Boolean indicating if the customer is a first-time orderer (prior_completed_orders = 0).
- `c`: Boolean indicating if the order was placed via the app.

## Workflow
1. [reuse skill: check-first-order-for-double-points | when: a = true | provides: "Double points" promotion]
2. If the reuse is not applicable, delegate to other conditions or default.
3. If the reuse is applicable and c = true, confirm "Double points" promotion.
4. If the reuse is applicable and c = false, delegate to other conditions or default.

## Verification
Confirm the promotion is "Double points" when a = true and c = true. Validate that no other conditions override this in the store's logic.

## Constraints / Guardrails
- Only applicable when a = true and c = true.
- Does not consider other conditions (b, d, e, f) as they are handled by separate skills.

## Output
"Double points" promotion if the customer is a first-time orderer and placed the order via the app.
