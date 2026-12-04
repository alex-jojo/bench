---
name: free-shipping-for-app-store-brand
description: |
  Apply "Free shipping" when app placement and store-brand items meet priority condition hierarchy
---

# Free Shipping for App Store Brand Orders (Revised)

## Purpose  
Trigger "Free shipping" promotion when app placement (c) and store-brand item inclusion (e) are true, following a prioritized condition evaluation framework  

## When to Use  
- Order includes store-brand item (e = true)  
- Order placed via app (c = true)  
- This condition is evaluated as the third priority in a structured hierarchy of three ordered conditions  

## Inputs / Expected Context  
- Boolean flags for the six facts (a-f)  
- Reuse reference to [reuse skill: evaluate-ordered-conditions-with-priority-hierarchy | when: promotion evaluation | provides: condition prioritization]  
- Promotion mapping: "Free shipping" for (c AND e)  

## Workflow  
1. Define condition: (c = true AND e = true)  
2. Define promotion label: "Free shipping"  
3. Use [reuse skill: evaluate-ordered-conditions-with-priority-hierarchy | when: promotion evaluation | provides: condition prioritization] to evaluate against all three ordered conditions  
4. If this condition is the first true in the hierarchy, apply "Free shipping" promotion  

## Verification  
Confirm that (c AND e) is true and that no higher-priority conditions (e.g., b AND d AND e, a AND d AND e) are true. Validate that the shared condition evaluation framework correctly applies "Free shipping" when this is the first matching condition  

## Constraints / Guardrails  
- Assumes condition hierarchy: (b AND d AND e) > (a AND d AND e) > (c AND e)  
- Does not handle overriding condition checks directly - relies on shared framework  
- Requires full set of six facts (a-f) for proper evaluation  
- Default "No promotion" only applies if all three conditions fail  

## Output  
"Free shipping" promotion applied when (c AND e) is true and no higher-priority conditions are met
