---
name: od-od11-h15
description: |
  Determine "No promotion" outcome when store-brand item (e) is false and conditions fail
---

# Store-Brand Absence Promotion Case

## Purpose  
Identify scenarios where the absence of store-brand items (e = false) leads to the default "No promotion" outcome despite other facts being true.  

## When to Use  
When evaluating orders lacking store-brand items (e is false) and the promotion-condition-evaluation skill determines no higher-priority conditions are met.  

## Inputs / Expected Context  
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend order)  
- Reuse reference to promotion-condition-evaluation skill  

## Workflow  
1. [reuse skill: promotion-condition-evaluation | when: evaluating promotion triggers | provides: first applicable promotion label]  
2. If the evaluation result is "No promotion," confirm this stems from e being false and no other conditions being satisfied.  

## Verification  
Ensure the promotion is "No promotion" only when e is false and all three conditions fail, as determined by the promotion-condition-evaluation skill.  

## Constraints / Guardrails  
- This skill only applies when e is explicitly false  
- The promotion-condition-evaluation skill must be used first to confirm no higher-priority conditions apply  
- Avoid assuming specific condition orders; rely on the shared evaluation logic  

## Output  
The "No promotion" label, confirmed through the promotion-condition-evaluation skill's evaluation of e = false and failed conditions.
