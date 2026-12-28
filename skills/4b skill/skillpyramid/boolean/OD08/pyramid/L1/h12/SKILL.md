---
name: OD-od08-h12
description: |
  Applies promotion based on sequential condition evaluation using the shared skill for condition logic.
---

# OD-od08-h12

## Purpose  
Delegates promotion determination to a shared condition-evaluation skill, ensuring six facts are used exactly once in condition checks.

## When to Use  
- When promotions depend on sequential condition evaluation with six distinct facts.  
- When the promotion is determined by the first true condition in a predefined order.  

## Inputs / Expected Context  
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (Saturday/Sunday).  
- The shared skill handles condition ordering and fact allocation.  

## Workflow  
[reuse skill: Sequential-Condition-Evaluation-for-Promotions | when: a, b, c, d, e, f | provides: promotion based on first true condition]  
The skill evaluates conditions in sequence, using each fact exactly once. The first true condition determines the promotion (e.g., "Free shipping"), otherwise "No promotion" is applied.

## Verification  
- Confirm the shared skill correctly allocates each fact to a unique condition.  
- Validate the first true condition in the evaluation order is applied.  
- Ensure the default "No promotion" is used when no conditions are met.  

## Constraints / Guardrails  
- The shared skill must enforce exact fact allocation across three conditions.  
- Conditions must be evaluated in the specified order.  
- The promotion for each condition must be explicitly defined.  

## Output  
The promotion applied based on the first true condition (e.g., "Double points", "CNY 20 off", "Free shipping") or "No promotion" if none of the conditions are met.
