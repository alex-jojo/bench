---
name: OD-od08-h16
description: |
  Applies "No promotion" when none of the three conditions in the sequential evaluation are met, delegating to the condition-evaluation skill.
---

# OD-od08-h16

## Purpose  
Applies the default "No promotion" when the sequential condition evaluation skill determines no conditions are met.

## When to Use  
- When the default promotion applies after evaluating three conditions in sequence.  
- When the six facts (a, b, c, d, e, f) are used exactly once across conditions.  

## Inputs / Expected Context  
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (Saturday/Sunday).  
- Three conditions defined in the Sequential-Condition-Evaluation-for-Promotions skill.  

## Workflow  
[reuse skill: Sequential-Condition-Evaluation-for-Promotions | when: a, b, c, d, e, f | provides: promotion result]  
If the evaluated promotion result is "No promotion", apply it. Otherwise, use the result from the condition evaluation.  

## Verification  
- Confirm the reuse reference correctly delegates to the condition-evaluation skill.  
- Validate that the default "No promotion" is applied when no conditions are met.  

## Constraints / Guardrails  
- The six facts must be used exactly once across conditions.  
- The condition evaluation order must follow the skill's defined sequence.  

## Output  
The promotion result from the condition evaluation skill, defaulting to "No promotion" if none apply.
