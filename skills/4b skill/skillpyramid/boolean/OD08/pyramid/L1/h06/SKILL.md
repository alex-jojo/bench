---
name: OD-od08-h06
description: |
  Applies promotions based on a sequential evaluation of conditions using six distinct facts (a, b, c, d, e, f) exactly once. Delegates to the shared skill for condition prioritization.
---

# OD-od08-h06

## Purpose  
Applies promotions based on a sequential evaluation of conditions, ensuring each of the six facts (a, b, c, d, e, f) is used exactly once. Delegates to the shared skill for condition prioritization.

## When to Use  
- When promotions are determined by evaluating conditions in a specific order.  
- When each of the six facts (a, b, c, d, e, f) must be used exactly once across three conditions.  

## Inputs / Expected Context  
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (Saturday/Sunday).  
- Three conditions, each using a unique combination of facts.  

## Workflow  
[reuse skill: Sequential-Condition-Evaluation-for-Promotions when: six facts (a, b, c, d, e, f) used exactly once | provides: promotion assignment]  
Evaluate conditions in sequence using the shared skill. The first true condition determines the promotion; otherwise, default to "No promotion".  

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
