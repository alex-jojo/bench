---
name: OD-od06-h07
description: |
  Apply "Free shipping" if the order was placed via the app and subtotal is ≥ CNY 200, using a condition evaluation framework
---

# Evaluate App + Subtotal ≥200 for Free Shipping

## Purpose  
Delegate promotion evaluation for "Free shipping" when the order was placed via the app (c) and subtotal is ≥ CNY 200 (d), using a reusable condition evaluation framework

## When to Use  
- When checking if the order qualifies for "Free shipping" based on app placement and subtotal  
- When prioritizing conditions in a structured evaluation sequence  

## Inputs / Expected Context  
- Boolean flags for the six facts (a-f)  
- Three ordered conditions:  
  1. `c AND d` → "Free shipping"  
  2. `e` → "CNY 20 off" (fallback if first condition fails)  
  3. `f` → "Double points" (fallback if first two conditions fail)  
- Default promotion label: "No promotion"  

## Workflow  
[reuse skill: evaluate-ordered-conditions-with-priority-hierarchy | when: checking promotion eligibility | provides: first applicable promotion]  
1. Define three conditions:  
   - Condition 1: `c AND d` → "Free shipping"  
   - Condition 2: `e` → "CNY 20 off"  
   - Condition 3: `f` → "Double points"  
2. Use the shared evaluation framework to check conditions in order  
3. Apply the first true condition or default if all fail  

## Verification  
Confirm the applied promotion matches the first true condition (e.g., "Free shipping" if `c AND d` is true) or "No promotion" if all conditions fail  

## Constraints / Guardrails  
- Conditions must be checked in strict priority order  
- Default is only applied when all three conditions explicitly fail  
- Assumes `e` and `f` are defined in the broader promotion logic  

## Output  
The first applicable promotion label ("Free shipping", "CNY 20 off", "Double points", or "No promotion") based on condition evaluation
