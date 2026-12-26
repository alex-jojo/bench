---
name: train-arrival-to-yunbo-hotel
description: |
  Select Yunbo Hotel specifically when the lead guest arrives by train (condition b is true), ensuring consistent application of the validated rule for train arrivals.
---

# Train Arrival to Yunbo Hotel  

## Purpose  
Select Yunbo Hotel specifically when the lead guest arrives by train, overriding other conditions per the validated rule.  

## When to Use  
- When the lead guest's intercity leg is a train (condition b is true)  
- When condition b is the first true condition in the evaluation sequence  

## Inputs / Expected Context  
- Condition b (train arrival) is true  
- Other conditions (a, c, d, e, f) are either false or secondary  

## Workflow  
1. Check if condition b (train arrival) is true.  
2. [reuse skill: train-arrival-to-yunbo-hotel | when: condition b is true | provides: Yunbo Hotel selection]  
3. The specialized skill handles the hotel selection logic per the validated rule.  

## Verification  
- Confirm condition b is true (train arrival).  
- Ensure the selected hotel matches the validated rule for train arrivals.  

## Constraints / Guardrails  
- Only applicable when condition b is true.  
- Overrides other conditions if b is the first true condition.  
- Does not apply to flights, buses, or cars (condition b is false).  

## Output  
**Yunbo Hotel** when the lead guest arrives by train (condition b is true).
