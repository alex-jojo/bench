---
name: OD-od06-h08
description: |
  Apply "No promotion" when all promotion conditions fail via shared evaluation framework
---

# Apply Default Promotion When Conditions Fail

## Purpose  
Delegate promotion evaluation to shared framework, applying "No promotion" when all conditions (c AND e, b AND d AND e, a AND d AND e) are explicitly false

## When to Use  
- When order is placed via Website (¬c), merchandise subtotal < CNY 200 (¬d), and no store-brand items (¬e)  
- When all three promotion conditions (c AND e, b AND d AND e, a AND d AND e) are explicitly false  
- When default "No promotion" must be applied through shared evaluation framework

## Inputs / Expected Context  
- Boolean flags for facts a-f (first-order, membership, app usage, subtotal ≥ 200, store-brand item, weekend order)  
- Three ordered promotion conditions:  
  1. c AND e (app + store-brand)  
  2. b AND d AND e (member + subtotal ≥ 200 + store-brand)  
  3. a AND d AND e (first-order + subtotal ≥ 200 + store-brand)  
- Default promotion label: "No promotion"

## Workflow  
[reuse skill: evaluate-ordered-conditions-with-priority-hierarchy | when: checking promotion eligibility | provides: promotion label]  
Verify shared framework correctly applies "No promotion" when all three conditions (c AND e, b AND d AND e, a AND d AND e) are false, despite membership (b) or first-order status (a)

## Verification  
Confirm "No promotion" is applied when:  
- Order channel is Website (¬c)  
- Subtotal < CNY 200 (¬d)  
- No store-brand items (¬e)  
- Shared framework evaluates all three conditions as false  

## Constraints / Guardrails  
- Only applies when all three conditions (c AND e, b AND d AND e, a AND d AND e) are false  
- Relies on shared framework's correct implementation of priority evaluation  
- Assumes conditions are checked in priority order with no overrides  

## Output  
"No promotion" when all three conditions fail, confirmed through shared framework evaluation
