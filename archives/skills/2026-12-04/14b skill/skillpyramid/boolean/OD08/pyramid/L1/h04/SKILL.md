---
name: od-od08-h04
description: |
  **Provisional Skill for Instance H04** with condition evaluation delegated to shared logic
---

# Provisional Skill for Instance H04

## Purpose  
Determine the correct promotion for an order where e = true (store-brand item) and all other facts (a-f) are false, using shared condition evaluation logic.

## When to Use  
When processing an order with e = true and a, b, c, d, f = false, and needing to resolve conflicting promotion determination outcomes.

## Inputs / Expected Context  
- Boolean facts: a = false, b = false, c = false, d = false, e = true, f = false  
- Default promotion label: "No promotion"  
- Three ordered conditions (configured externally) that consume all six facts exactly once  

## Workflow  
1. [reuse skill: evaluate-conditions-and-apply-promotion | when: evaluating promotion conditions | provides: promotion label]  
   - Pass the six boolean facts (a-f) and the three ordered conditions to the shared evaluation logic  
   - The shared logic will apply the first true condition or default promotion  
2. Confirm the output label is not "No promotion" when e = true, as previously observed  

## Verification  
Validate that the promotion label is correctly determined by the shared logic, resolving the prior "No promotion" error when e = true.  

## Constraints / Guardrails  
- Requires the three ordered conditions to be configured to consume all six facts exactly once  
- Assumes the shared skill's condition logic correctly maps e = true to a valid promotion  

## Output  
The resolved promotion label (e.g., "CNY 20 off") based on the shared evaluation logic
