---
name: OD-od04-h16
description: |
  Applies the default "No promotion" when none of the three conditions are met. The conditions are structured to exclude scenarios where the customer is a first-time orderer (a), used the app (c), or met the subtotal threshold (d), but the specific combinations in this case (e.g., `f and not d`, `c and not e`, `a and not b`) all evaluate to false, leading to the default.
---

# Check First Order for Double Points

## Purpose
Identifies if the customer is a first-time orderer and applies the "Double points" promotion.

## When to Use
When the customer's order is a first-time order (a = true).

## Inputs / Expected Context
- `a`: Boolean indicating if the customer is a first-time orderer (prior_completed_orders = 0).

## Workflow
1. [reuse skill: check-first-order-for-double-points | when: a = true | provides: "Double points" promotion]  
2. If the above condition is false, evaluate the three conditions in order:  
   - Condition 1: `f and not d` (order on weekend but subtotal < 200)  
   - Condition 2: `c and not e` (app used but no store-brand item)  
   - Condition 3: `b or c` (member or app user)  
3. If none of the three conditions are met, apply the default promotion "No promotion".

## Verification
Confirm the promotion is "Double points" when a = true. Validate that no other conditions override this in the store's logic.

## Constraints / Guardrails
- Only applicable when a = true.  
- Does not consider other conditions (b, c, d, e, f) as they are handled by separate skills.

## Output
"Double points" promotion if the customer is a first-time orderer; otherwise, apply the default promotion based on the three conditions.
