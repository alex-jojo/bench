---
name: od-od06-h03
description: |
  Determine if "Free shipping" applies based on first-order, subtotal, and store-brand item conditions
---

# Free Shipping for First-Order Subtotal with Store-Brand Item

## Purpose  
Check if the promotion "Free shipping" applies based on the combination of first-order status, subtotal, and store-brand item presence using a shared condition evaluation framework

## When to Use  
- When evaluating if a first-time customer with a CNY 200+ subtotal and store-brand item qualifies for free shipping  
- When using the shared condition evaluation framework with priority hierarchy  

## Inputs / Expected Context  
- Boolean flags for facts a (first order), d (subtotal ≥ CNY 200), e (store-brand item)  
- Three ordered conditions defined as:  
  1. a AND d AND e → "Free shipping"  
  2. b AND d AND e → "CNY 20 off"  
  3. c AND e → "Double points"  
- Default promotion label: "No promotion"  

## Workflow  
[reuse skill: evaluate-ordered-conditions-with-priority-hierarchy | when: evaluating promotion conditions | provides: promotion label]  
1. Use the shared condition evaluation framework to check the three ordered conditions in priority sequence  
2. The framework will apply the first true condition or default to "No promotion" if all conditions fail  

## Verification  
Confirm that the first true condition matches the applied promotion or that the default was used when all conditions failed  

## Constraints / Guardrails  
- Conditions must be checked in strict priority order  
- Default is only applied when all three conditions are explicitly false  
- Assumes conditions are mutually exclusive and non-overlapping  

## Output  
The promotion label "Free shipping" if Condition 1 is true, or the default "No promotion" if all conditions fail
