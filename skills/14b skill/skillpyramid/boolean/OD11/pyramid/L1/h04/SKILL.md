---
name: od-od11-h04
description: |
  Validate promotion invalidation when all six facts are true using shared condition evaluation
---

# When All Six Facts Are True

## Purpose  
Confirm "Double points" is invalid when all six customer order facts (a-f) are true by delegating to shared promotion condition evaluation logic.  

## When to Use  
When analyzing scenarios where all six boolean facts are true and feedback confirms "Double points" is incorrect, requiring evaluation of alternative condition prioritization.  

## Inputs / Expected Context  
- All six boolean facts (a, b, c, d, e, f) are true  
- Feedback ruling out "Double points" as the correct promotion  
- Access to the `promotion-condition-evaluation` skill  

## Workflow  
1. [reuse skill: promotion-condition-evaluation | when: all six facts true | provides: evaluate promotion conditions]  
2. Verify the shared evaluation identifies the first applicable promotion (e.g., "Free shipping" or "CNY 20 off") based on condition prioritization  
3. Confirm "Double points" is not selected as the first-matching promotion  

## Verification  
Ensure the shared evaluation skill correctly prioritizes conditions (e.g., `e` overriding `b AND c`) and returns a promotion other than "Double points" when all six facts are true.  

## Constraints / Guardrails  
- Preservation of condition evaluation order (e.g., `e` takes precedence over `b AND c`)  
- Default promotion ("No promotion") remains untested in this specific scenario  

## Output  
Confirmation that "Double points" is invalid when all six facts are true, with the correct promotion determined by the shared condition evaluation process
