---
name: OD-od06-h13
description: |
  Determine promotion for first-order member app users with condition prioritization
---

# Promotion Evaluation for First-Order Member App Users

## Purpose  
Apply the correct promotion based on ordered conditions for first-time member app orders, prioritizing (a AND b AND c) → "Double points" over other potential promotions

## When to Use  
- When evaluating promotions for orders that are the customer's first (a)  
- When the customer is a Member (b)  
- When the order was placed via the app (c)  

## Inputs / Expected Context  
- Boolean flags for facts a (first order), b (member status), c (app placement), d (subtotal ≥ CNY 200), e (store-brand item), f (weekend order)  
- Three ordered conditions:  
  1. (a AND b AND c) → "Double points"  
  2. (d AND e) → "Free shipping"  
  3. (f) → "CNY 20 off"  
- Default promotion: "No promotion"  

## Workflow  
[reuse skill: evaluate-ordered-conditions-with-priority-hierarchy | when: evaluating promotions | provides: promotion label]  
1. Use the shared condition evaluation framework to check the three ordered conditions and default  

## Verification  
Confirm that the shared skill's evaluation of conditions (1 → 2 → 3) matches the applied promotion, or that the default was used when all conditions failed  

## Constraints / Guardrails  
- Conditions must be evaluated in strict order (1 → 2 → 3) via the shared skill  
- Default is only applied when all three conditions are explicitly false  
- Assumes facts a-f are correctly identified in the order context  

## Output  
The first applicable promotion label ("Double points", "Free shipping", "CNY 20 off", or "No promotion") based on condition evaluation
