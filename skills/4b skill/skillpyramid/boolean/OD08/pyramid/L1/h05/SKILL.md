---
name: OD-od08-h05
description: |
  Determines the correct promotion ("CNY 20 off") by delegating sequential condition evaluation to a shared skill, ensuring all six facts are used exactly once.
---

# OD-od08-h05

## Purpose  
Applies "CNY 20 off" promotion by leveraging a shared skill for structured condition evaluation, ensuring all six facts (a, b, c, d, e, f) are used exactly once.

## When to Use  
- When the promotion is determined by evaluating conditions in a specific order.  
- When each of the six facts (a, b, c, d, e, f) must be used exactly once across three conditions.  

## Inputs / Expected Context  
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (Saturday/Sunday).  
- Three conditions, each using a unique combination of facts.  

## Workflow  
1. [reuse skill: Sequential-Condition-Evaluation-for-Promotions | when: conditions evaluated | provides: sequential condition checks]  
2. The shared skill evaluates the three conditions in order, using each fact exactly once.  
3. The first true condition determines the promotion (e.g., "CNY 20 off"), otherwise "No promotion" is applied.  

## Verification  
- Confirm that each of the six facts is used exactly once across the three conditions.  
- Validate that the first true condition in the evaluation order is applied.  
- Ensure the default "No promotion" is used when no conditions are met.  

## Constraints / Guardrails  
- Each fact (a, b, c, d, e, f) must be used exactly once across the three conditions.  
- Conditions must be evaluated in the specified order.  
- The promotion for each condition must be explicitly defined.  

## Output  
The promotion applied based on the first true condition (e.g., "CNY 20 off") or "No promotion" if none of the conditions are met.
