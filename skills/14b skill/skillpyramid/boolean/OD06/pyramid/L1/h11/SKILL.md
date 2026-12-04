---
name: od-od06-h11
description: |
  Determine promotion for instance H11 using condition evaluation framework
---

# Determine Promotion for Instance H11

## Purpose  
Apply the "Double points" promotion when customer's first order (`a = true`) and they are a member (`b = true`), using a reusable condition evaluation framework

## When to Use  
- When evaluating promotion for instance H11 with known facts `a` and `b`  
- When the first condition (a ∧ b) takes precedence over other conditions  
- When the weekend order day (`f`) is irrelevant due to earlier condition match  

## Inputs / Expected Context  
- Boolean flags for facts a-f  
- Three ordered conditions defined as logical expressions  
- Default promotion label "No promotion"  

## Workflow  
[reuse skill: evaluate-ordered-conditions-with-priority-hierarchy | when: evaluating promotion conditions | provides: promotion determination]  
1. Define three ordered conditions:  
   - Condition 1: `a AND b` → "Double points"  
   - Condition 2: [unresolved, not tested in this instance]  
   - Condition 3: [unresolved, not tested in this instance]  
2. Pass the defined conditions and default promotion to the shared evaluation framework  
3. The framework will return the first applicable promotion based on condition evaluation  

## Verification  
Confirm that "Double points" is applied when `a` and `b` are true, or "No promotion" when all conditions fail  

## Constraints / Guardrails  
- Condition 1 takes precedence over all other conditions  
- Weekend order day (`f`) is irrelevant if Condition 1 is met  
- Other conditions remain untested in this instance  

## Output  
Promotion label "Double points" if Condition 1 is true, otherwise "No promotion" based on condition evaluation
