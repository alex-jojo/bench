---
name: OD-od08-h17
description: |
  The correct promotion for the order is "No promotion". The three conditions evaluated were all false, leading to the default.
---

# OD-od08-h17

## Purpose  
Determines the promotion for an order by evaluating three conditions in sequence, ensuring each of the six facts (a, b, c, d, e, f) is used exactly once. Applies the first true condition's promotion, defaulting to "No promotion" if none apply.

## When to Use  
- When promotions are determined by evaluating conditions in a specific order.  
- When each of the six facts (a, b, c, d, e, f) must be used exactly once across three conditions.  

## Inputs / Expected Context  
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (Saturday/Sunday).  
- Three conditions, each using a unique combination of facts.  

## Workflow  
[reuse skill: Sequential-Condition-Evaluation-for-Promotions | when: evaluating conditions | provides: sequential evaluation using six distinct facts]  
The promotion is determined by the first true condition in the evaluation order. If none of the three conditions are met, "No promotion" is applied.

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
