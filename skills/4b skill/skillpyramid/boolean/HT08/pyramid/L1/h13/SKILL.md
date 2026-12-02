---
name: HT-ht08-h13
description: |
  **Skill:** When the lead guest's intercity leg is a train (condition b is true), delegate to the validated rule for Yunbo Hotel selection.
---

# Train Arrival Hotel Selection

## Purpose  
Delegate hotel selection to the validated rule for train arrivals, ensuring consistency with the shared reusable skill.

## When to Use  
- When the lead guest's intercity leg is a train (condition b is true)  
- When condition b is the first true condition in the evaluation sequence  

## Inputs / Expected Context  
- Condition b (train arrival) is true  
- Other conditions (a, c, d, e, f) are either false or secondary  

## Workflow  
1. Check if condition b (train arrival) is true.  
2. [reuse skill: train-arrival-to-yunbo-hotel | when: condition b is true | provides: select Yunbo Hotel].  
3. Delegates to this skill when condition b is the first valid criterion.  

## Verification  
- Confirm condition b is true (train arrival).  
- Ensure the selected hotel matches the validated rule for train arrivals (Yunbo Hotel).  

## Constraints / Guardrails  
- Only applicable when condition b is true.  
- Overrides other conditions if b is the first true condition.  
- Does not apply to flights, buses, or cars (condition b is false).  

## Output  
**Yunbo Hotel** when the lead guest arrives by train (condition b is true).
