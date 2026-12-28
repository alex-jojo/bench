---
name: OD-od08-h11
description: |
  Applies promotion based on sequential condition evaluation using the shared promotion logic.
---

# OD-od08-h11

## Purpose  
Applies promotion based on sequential condition evaluation using the shared promotion logic.

## When to Use  
- When promotions are determined by evaluating conditions in a specific order.  
- When the first true condition among a, c, d (first order, app, subtotal) determines the promotion.  

## Inputs / Expected Context  
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (Saturday/Sunday).  
- The first condition to evaluate is a, c, d.  

## Workflow  
[reuse skill: Sequential-Condition-Evaluation-for-Promotions | when: a, c, d | provides: promotion assignment]  
The promotion is determined by evaluating conditions in sequence. The first true condition (a, c, d) applies "Double points". If this condition fails, subsequent conditions (e, f) or (b, e, f) are evaluated. If none apply, "No promotion" is used.  

## Verification  
- Confirm that the first true condition (a, c, d) triggers "Double points".  
- Validate that the shared skill correctly evaluates conditions in order.  
- Ensure the default "No promotion" is used when no conditions are met.  

## Constraints / Guardrails  
- The shared skill must use all six facts exactly once across three conditions.  
- Conditions must be evaluated in the specified order (a, c, d → e, f → b, e, f).  
- The promotion for each condition must be explicitly defined.  

## Output  
The promotion applied based on the first true condition (e.g., "Double points", "CNY 20 off", "Free shipping") or "No promotion" if none of the conditions are met.
