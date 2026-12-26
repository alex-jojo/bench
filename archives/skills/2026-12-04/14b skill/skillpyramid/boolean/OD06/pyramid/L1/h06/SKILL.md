---
name: OD-od06-h06
description: |
  Apply "Double points" promotion for first-order customers using ordered condition evaluation
---

# Double Points for First Orders

## Purpose  
Apply "Double points" promotion when the customer's first order (`a`) is true, using a reusable condition evaluation framework

## When to Use  
- When checking if a customer's first order qualifies for "Double points"  
- When conditions must be evaluated in priority order with fallback to default promotion  

## Inputs / Expected Context  
- Boolean flags for facts `a` (first order), `b` (member status), `c` (app order), `d` (subtotal ≥ CNY 200), `e` (store-brand item), `f` (weekend order)  
- Default promotion "No promotion"  

## Workflow  
1. [reuse skill: evaluate-ordered-conditions-with-priority-hierarchy | when: promotion evaluation | provides: condition-based promotion selection]  
   - Define three conditions in priority order:  
     - Condition 1: `a` (first order) → "Double points"  
     - Condition 2: `b AND d AND e` (member + subtotal ≥ CNY 200 + store-brand item) → "CNY 20 off"  
     - Condition 3: `f AND c` (weekend + app order) → "Free shipping"  
   - Default to "No promotion" if all conditions fail  

## Verification  
Confirm that "Double points" is applied when `a` is true, or that fallback promotions are used when `a` is false  

## Constraints / Guardrails  
- Assumes all six facts (a-f) are defined and available for evaluation  
- Conditions must be mutually exclusive and non-overlapping  
- Default is only applied when all three conditions explicitly fail  

## Output  
"Double points" promotion if `a` is true, or fallback promotion based on condition priority hierarchy
