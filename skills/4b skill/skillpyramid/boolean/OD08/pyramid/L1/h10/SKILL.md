---
name: OD-od08-h10
description: |
  Applies promotion based on sequential condition evaluation using the shared framework for condition-order-driven promotions.
---

# OD-od08-h10  

## Purpose  
Applies the correct promotion based on a sequential evaluation of conditions, leveraging the shared framework for condition-order-driven promotions.

## When to Use  
- When determining promotions based on a specific order of condition checks.  
- When the promotion depends on the first true condition among three defined criteria.  

## Inputs / Expected Context  
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (Saturday/Sunday).  
- Three conditions, each using a unique combination of facts.  

## Workflow  
[reuse skill: Sequential-Condition-Evaluation-for-Promotions | when: evaluating conditions | provides: promotion assignment based on first true condition]  
The skill evaluates the three conditions in sequence, ensuring each of the six facts is used exactly once. The first true condition determines the promotion, defaulting to "No promotion" if none apply.  

## Verification  
- Confirm that the shared framework correctly evaluates conditions in order.  
- Validate that the first true condition is applied as per the store's rules.  
- Ensure the default "No promotion" is used when no conditions are met.  

## Constraints / Guardrails  
- The conditions must be evaluated in the specified order.  
- Each fact (a, b, c, d, e, f) must be used exactly once across the three conditions.  
- The promotion for each condition must be explicitly defined.  

## Output  
The promotion applied based on the first true condition (e.g., "Double points", "CNY 20 off", "Free shipping") or "No promotion" if none of the conditions are met.
