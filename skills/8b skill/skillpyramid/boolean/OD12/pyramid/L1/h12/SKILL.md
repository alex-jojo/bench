---
name: od-od12-h12
description: |
  Evaluates promotion eligibility using sequential condition checks and maps results to promotions.
---

## Skill: 
[reuse skill: condition-evaluation-in-order | when: conditions require sequential fact checking | provides: ordered promotion determination]

## Purpose
Evaluate promotion eligibility by sequentially checking conditions and mapping the first true condition to the appropriate promotion.

## When to Use
When determining promotions based on customer order details, including first-time orders, membership status, app usage, subtotal, store-brand items, and order day.

## Inputs / Expected Context
- A set of six facts (a-f) with boolean values.
- A predefined order of conditions to evaluate:  
  1. `a AND b` (first order and member)  
  2. `c OR d` (app order or subtotal ≥200)  
  3. `e AND f` (store-brand item and weekend order)

## Workflow
1. Trigger the `condition-evaluation-in-order` skill to evaluate the three conditions in sequence.
2. Use the result of the first true condition or the default "No promotion" if all conditions fail.
3. Map the evaluation result to the corresponding promotion:
   - First condition (a AND b): "Double points"
   - Second condition (c OR d): "CNY 20 off"
   - Third condition (e AND f): "Free shipping"
   - Default: "No promotion"

## Verification
Confirm the first true condition in the ordered list is selected and mapped to the appropriate promotion. Validate that "No promotion" is returned when all conditions are false.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order.
- Each fact (a-f) is used exactly once across the three conditions.
- The default "No promotion" applies only if all conditions are false.

## Output
The promotion corresponding to the first true condition or "No promotion" if all conditions fail.
