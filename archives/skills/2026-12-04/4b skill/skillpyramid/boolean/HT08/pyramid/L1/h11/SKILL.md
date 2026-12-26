---
name: HT-ht08-h11
description: |
  **Skill:** Delegate hotel selection to the validated rule for train arrivals, ensuring consistency with the shared operational logic.
---

# HT-ht08-h11: Train Arrival Hotel Selection

## Purpose  
Delegate hotel selection to the validated rule for train arrivals, ensuring consistency with the shared operational logic.

## When to Use  
- When the lead guest's intercity leg is a train (condition b is true)  
- When condition b is the first true condition in the evaluation sequence  

## Inputs / Expected Context  
- Condition b (train arrival) is true  
- Other conditions (a, c, d, e, f) are either false or secondary  

## Workflow  
1. Check if condition b (train arrival) is true.  
2. If true, [reuse skill: train-arrival-to-yunbo-hotel | when: condition b is true | provides: Yunbo Hotel selection]  

## Verification  
- Confirm condition b is true (train arrival).  
- Ensure the selected hotel matches the validated rule for train arrivals.  

## Constraints / Guardrails  
- Only applicable when condition b is true.  
- Overrides other conditions if b is the first true condition.  
- Does not apply to flights, buses, or cars (condition b is false).  

## Output  
**Yunbo Hotel** when the lead guest arrives by train (condition b is true).
