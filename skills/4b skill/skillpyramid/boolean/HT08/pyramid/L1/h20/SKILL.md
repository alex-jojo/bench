---
name: HT-ht08-h20
description: |
  Determine the correct hotel when the lead guest arrives by train (condition b is true), delegating to a validated rule for train arrivals.
---

# HT-ht08-h20 Rewritten Skill  

## Purpose  
Determine the correct hotel when the lead guest arrives by train (condition b is true), delegating to a validated rule for train arrivals.  

## When to Use  
- When the lead guest's intercity leg is a train (condition b is true)  
- When condition b is the first true condition in the evaluation sequence  

## Inputs / Expected Context  
- Condition b (train arrival) is true  
- Other conditions (a, c, d, e, f) are either false or secondary  

## Workflow  
1. Check if condition b (train arrival) is true.  
2. [reuse skill: train-arrival-to-yunbo-hotel | when: b = true | provides: Yunbo Hotel selection]  
3. Delegates to the train-arrival-to-yunbo-hotel skill when condition b is true.  

## Verification  
- Confirm condition b is true (train arrival).  
- Ensure the selected hotel matches the validated rule for train arrivals (Yunbo Hotel).  

## Constraints / Guardrails  
- Only applicable when condition b is true.  
- Overrides other conditions if b is the first true condition.  
- Does not apply to flights, buses, or cars (condition b is false).  

## Output  
**Yunbo Hotel** when the lead guest arrives by train (condition b is true).
