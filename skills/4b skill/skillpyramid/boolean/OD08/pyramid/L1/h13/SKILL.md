---
name: OD-od08-h13
description: |
  Applies "No promotion" when none of the three conditions (a, b, c, d, e, f) are met, using a shared condition-evaluation skill.
---

# OD-od08-h13

## Purpose  
Applies "No promotion" when none of the three conditions (a, b, c, d, e, f) are met, leveraging a shared condition-evaluation skill for promotion logic.

## When to Use  
- When promotions are determined by evaluating conditions in sequence with six distinct facts.  
- When the default "No promotion" is applied when no conditions are met.  

## Inputs / Expected Context  
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (Saturday/Sunday).  
- Three conditions, each using a unique combination of facts.  

## Workflow  
1. [reuse skill: Sequential-Condition-Evaluation-for-Promotions | when: evaluating conditions | provides: sequential evaluation of conditions using six facts]  
2. If the shared skill returns "No promotion", apply the default label.  
3. If the shared skill identifies a true condition, apply the corresponding promotion.  

## Verification  
- Confirm the shared skill correctly evaluates conditions in sequence.  
- Validate the default "No promotion" is applied when no conditions are met.  
- Ensure the six facts are used exactly once across conditions.  

## Constraints / Guardrails  
- The shared skill must evaluate conditions in the specified order.  
- The promotion labels must align with the shared skill's outputs.  
- No manual condition checks are allowed; reuse references must be used.  

## Output  
The promotion applied based on the shared skill's evaluation (e.g., "Double points", "CNY 20 off", "Free shipping", or "No promotion").
