---
name: promotion-condition-evaluation-framework
description: |
  A high-level framework for determining promotions based on sequential condition checks.
---

# Promotion Condition Evaluation Framework  

## Purpose  
A structured approach to apply promotions by evaluating conditions in order, with the first true condition determining the promotion.  

## When to Use  
When a system needs to evaluate multiple conditions in sequence to determine the applicable promotion, with a fallback to a default if no conditions are met.  

## Inputs / Expected Context  
- Six factual attributes (a–f): first order, membership, app usage, subtotal, store-brand item, weekend placement.  
- Three conditional rules (Condition 1, 2, 3) and a default promotion.  

## Workflow  
1. Evaluate the first condition in sequence.  
2. If the condition is true, apply the associated promotion.  
3. If the condition is false, proceed to the next condition.  
4. If all conditions are false, apply the default promotion ("No promotion").  

## Verification  
- Confirm the first true condition matches the applied promotion.  
- Validate that the default is used only when no conditions are met.  

## Constraints / Guardrails  
- Conditions must be checked in the specified order.  
- Facts (a–f) must be evaluated against the conditions.  
- Default applies only when all conditions are false.  

## Output  
The promotion applied based on the first true condition or the default.
