---
name: OD-od11-h16
description: |
  Skill for Future Cases: Determine "No promotion" outcome via condition evaluation
---

# Skill for Future Cases: No Promotion Determination

## Purpose  
Determine when the default "No promotion" applies by delegating fact-combination evaluation to a shared promotion-condition-evaluation skill.

## When to Use  
When analyzing orders where all three promotion conditions fail, ensuring the default "No promotion" is applied correctly based on the fixed evaluation order.

## Inputs / Expected Context  
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend order)  
- Predefined promotion conditions and their order (managed by shared skill)  

## Workflow  
1. [reuse skill: promotion-condition-evaluation | when: evaluating promotion triggers | provides: first applicable promotion label]  
2. Confirm the shared skill returns "No promotion" as the default when all conditions fail.  
3. Verify the outcome aligns with the fixed condition order and fact constraints.  

## Verification  
Ensure the "No promotion" result stems from all three conditions being false, as determined by the shared skill's evaluation of facts a-f.  

## Constraints / Guardrails  
- Rely solely on the shared promotion-condition-evaluation skill for logic consistency.  
- Do not reimplement condition evaluation or fact-checking rules locally.  

## Output  
The "No promotion" label, confirmed via the shared skill's evaluation of all conditions failing.
