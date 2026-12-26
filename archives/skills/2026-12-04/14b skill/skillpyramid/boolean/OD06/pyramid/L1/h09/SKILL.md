---
name: OD-od06-h09
description: |
  Apply "No promotion" when all six facts (a-f) are false using condition evaluation framework
---

# Apply Default Promotion for Unmet Conditions

## Purpose  
Trigger the default "No promotion" label when none of the six facts (a-f) are true, leveraging the shared condition evaluation framework

## When to Use  
- When all six facts (a-f) are explicitly false  
- When the order does not meet any of the three prioritized promotion conditions  
- When the default "No promotion" must be applied based on fact evaluation  

## Inputs / Expected Context  
- Boolean status of all six facts (a-f)  
- Reuse of the condition evaluation framework with three prioritized conditions  

## Workflow  
[reuse skill: evaluate-ordered-conditions-with-priority-hierarchy | when: all six facts (a-f) are false | provides: default promotion evaluation]  
1. Confirm all six facts (a-f) are false  
2. The shared framework will evaluate conditions and apply "No promotion" as the default when all conditions fail  

## Verification  
Validate that "No promotion" is applied when all six facts (a-f) are false, as confirmed by the H09 trajectory  

## Constraints / Guardrails  
- Only applies when all six facts are explicitly false  
- Assumes the three prioritized conditions are defined elsewhere  
- Does not handle cases where any fact is true  

## Output  
The "No promotion" label when all six facts (a-f) are false, determined through the shared condition evaluation framework
