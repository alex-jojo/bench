---
name: OD-od08-h15
description: |
  Evaluates promotions based on sequential condition checks, delegating to a shared condition-evaluation skill for accurate promotion assignment.
---

# OD-od08-h15  

## Purpose  
Applies promotions based on a sequential evaluation of conditions, leveraging a shared skill to ensure accurate promotion assignment when a is true and other conditions do not trigger specific promotions.

## When to Use  
- When promotions are determined by evaluating conditions in a specific order.  
- When the first true condition (a) does not map to "Double points" and other conditions are not met.  

## Inputs / Expected Context  
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (Saturday/Sunday).  
- Three conditions, each using a unique combination of facts.  

## Workflow  
[reuse skill: Sequential-Condition-Evaluation-for-Promotions | when: a is true and other conditions are false | provides: promotion assignment based on first true condition]  
- The skill evaluates the three conditions in order, ensuring each of the six facts is used exactly once.  
- If the first condition (a) is true but does not map to "Double points", the skill defaults to "No promotion" as the correct label.  
- The promotion is determined by the first true condition or defaults to "No promotion" if none apply.  

## Verification  
- Confirm that the shared skill correctly evaluates conditions in order and applies the first true promotion.  
- Validate that "No promotion" is used when a is true and other conditions do not trigger specific promotions.  

## Constraints / Guardrails  
- The shared skill must evaluate conditions in the specified order.  
- The promotion for each condition must be explicitly defined.  
- The skill must ensure each fact is used exactly once across the three conditions.  

## Output  
The promotion applied based on the first true condition (e.g., "No promotion") or "No promotion" if none of the conditions are met.
