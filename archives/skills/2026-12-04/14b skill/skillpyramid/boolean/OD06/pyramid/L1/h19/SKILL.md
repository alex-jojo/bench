---
name: OD-od06-h19
description: |
  Determine the correct promotion for Instance H19 using ordered condition evaluation
---

# Determine Promotion for Instance H19

## Purpose  
Apply the correct promotion for Instance H19 by evaluating three ordered conditions using a reusable priority hierarchy framework

## When to Use  
- When processing Instance H19 with known facts: a (true), b (true), c (false), d (true), e (false), f (false)  
- When evaluating promotions based on the six facts (a-f) structured into three ordered conditions  
- When conditions must be checked sequentially with priority, and the first true condition overrides lower ones  

## Inputs / Expected Context  
- Boolean flags for the six facts (a-f)  
- Three ordered conditions:  
  - Condition 1: a AND b → "Double points"  
  - Condition 2: d → "Free shipping"  
  - Condition 3: (default "No promotion")  

## Workflow  
1. [reuse skill: evaluate-ordered-conditions-with-priority-hierarchy | when: evaluating promotions | provides: first applicable promotion]  
   - Pass the six facts (a-f)  
   - Define three conditions:  
     - Condition 1: a AND b → "Double points"  
     - Condition 2: d → "Free shipping"  
     - Condition 3: (default "No promotion")  

## Verification  
Confirm that the first true condition (in order) matches the applied promotion, or that the default was used when all conditions failed  

## Constraints / Guardrails  
- Assumes facts a, b, d are true and c, e, f are false as per Instance H19  
- Default is only applied when all three conditions are explicitly false  
- Conditions are defined in priority order (1 > 2 > 3)  

## Output  
The first applicable promotion label ("Double points", "Free shipping", or "No promotion") based on condition evaluation
