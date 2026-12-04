---
name: evaluate-ordered-conditions-with-priority-hierarchy
description: |
  Evaluate three ordered conditions with priority hierarchy to determine the first applicable promotion or default
---

# Evaluate Ordered Conditions with Priority Hierarchy

## Purpose  
Provide a reusable framework for checking three ordered conditions with priority hierarchy, applying the first true condition and defaulting to "No promotion" if all fail

## When to Use  
- When evaluating promotions based on six facts (a-f) structured into three ordered conditions  
- When conditions must be checked sequentially with priority, and the first true condition overrides lower ones  
- When defaulting to "No promotion" is required if all conditions fail  

## Inputs / Expected Context  
- Boolean flags for the six facts (a-f)  
- Three ordered conditions defined as logical expressions (e.g., "c AND e", "b AND d AND e")  
- A default promotion label ("No promotion")  

## Workflow  
1. Check the first condition using the six facts  
2. If true, apply the corresponding promotion and stop evaluation  
3. If false, check the second condition using the same facts  
4. If true, apply the corresponding promotion and stop evaluation  
5. If false, check the third condition using the same facts  
6. If true, apply the corresponding promotion and stop evaluation  
7. If all conditions are false, apply the default promotion ("No promotion")  

## Verification  
Confirm that the first true condition (in order) matches the applied promotion, or that the default was used when all conditions failed  

## Constraints / Guardrails  
- Conditions must be mutually exclusive and non-overlapping  
- Default is only applied when all three conditions are explicitly false  
- Assumes conditions are defined with clear priority order  

## Output  
The first applicable promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") based on condition evaluation
