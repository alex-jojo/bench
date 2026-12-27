---
name: check-first-order-for-double-points
description: |
  Applies "Double points" promotion if the customer is a first-time orderer.
---

# Check First Order for Double Points

## Purpose
Identifies if the customer is a first-time orderer and applies the "Double points" promotion.

## When to Use
When the customer's order is a first-time order (a = true).

## Inputs / Expected Context
- `a`: Boolean indicating if the customer is a first-time orderer (prior_completed_orders = 0).

## Workflow
1. Check if the customer is a first-time orderer (a = true).
2. If true, apply the "Double points" promotion.
3. If false, [reuse skill: check-first-order-for-double-points | when: a = false | provides: delegation to other conditions].

## Verification
Confirm the promotion is "Double points" when a = true. Validate that no other conditions override this in the store's logic.

## Constraints / Guardrails
- Only applicable when a = true.
- Does not consider other conditions (b, c, d, e, f) as they are handled by separate skills.

## Output
"Double points" promotion if the customer is a first-time orderer.
