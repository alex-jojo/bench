---
name: CO-co12-h08
description: |
  Determines team ownership for file paths by delegating to a shared atomic extraction skill for path component analysis.
---

# CO-co12-h08  

## Purpose  
Delegates file path analysis to a shared atomic skill to determine team ownership based on directory components.  

## When to Use  
When evaluating file paths to assign team ownership, use this skill to trigger the shared logic for path component checks.  

## Inputs / Expected Context  
- File path to analyze  
- Conditions to evaluate in order: a (payments), b (tests), c (generated), d (v2), e (models)  

## Workflow  
[reuse skill: downward-atomic-extraction-shared-part | when: evaluating file path components | provides: team assignment via path analysis]  

## Verification  
Confirm the team assignment by checking the first true condition in the ordered evaluation.  

## Constraints / Guardrails  
- Conditions are evaluated in the specified order.  
- The default team is used only when none of the conditions are met.  
- The presence of `generated`, `v2`, or `models` in any directory component may influence the team assignment.  

## Output  
The team assigned based on the first true condition in the ordered evaluation.
