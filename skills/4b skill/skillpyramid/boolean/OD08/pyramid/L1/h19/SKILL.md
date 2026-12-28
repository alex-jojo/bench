---
name: OD-od08-h19
description: |
  Applies the correct promotion based on condition evaluation, leveraging a shared sequential logic for fact-based decision-making.
---

# OD-od08-h19  

## Purpose  
Applies the correct promotion based on condition evaluation, leveraging a shared sequential logic for fact-based decision-making.

## When to Use  
- When determining promotions based on a sequence of conditions using six distinct facts.  
- When the first true condition in a specific order dictates the promotion.  

## Inputs / Expected Context  
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (Saturday/Sunday).  
- Three conditions, each using a unique combination of facts.  

## Workflow  
[reuse skill: Sequential-Condition-Evaluation-for-Promotions | when: evaluating conditions in sequence using six facts | provides: sequential condition evaluation with six facts]  
1. The shared skill evaluates conditions in order, ensuring each fact is used exactly once.  
2. The first true condition determines the promotion (e.g., "Double points", "CNY 20 off", "Free shipping").  
3. If no conditions are true, the default "No promotion" is applied.  

## Verification  
- Confirm that each of the six facts is used exactly once across the three conditions.  
- Validate that the first true condition in the evaluation order is applied.  
- Ensure the default "No promotion" is used when no conditions are met.  

## Constraints / Guardrails  
- Each fact (a, b, c, d, e, f) must be used exactly once across the three conditions.  
- Conditions must be evaluated in the specified order.  
- The promotion for each condition must be explicitly defined.  

## Output  
The promotion applied based on the first true condition (e.g., "Double points", "CNY 20 off", "Free shipping") or "No promotion" if none of the conditions are met.
