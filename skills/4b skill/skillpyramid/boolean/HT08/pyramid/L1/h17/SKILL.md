---
name: HT-ht08-h17
description: |
  Determine the contract hotel based on the first true condition in the evaluation sequence, with specific logic for train arrivals.
---

# HT-ht08-h17

## Purpose  
Determine the contract hotel based on the first true condition in the evaluation sequence, with specific logic for train arrivals.

## When to Use  
- When the lead guest's intercity leg is a train (condition b is true)  
- When condition b is the first true condition in the evaluation sequence  

## Inputs / Expected Context  
- Condition b (train arrival) is true  
- Other conditions (a, c, d, e, f) are either false or secondary  

## Workflow  
1. Check if condition b (train arrival) is true.  
2. [reuse skill: train-arrival-to-yunbo-hotel | when: condition b is true | provides: select Yunbo Hotel]  
3. If condition b is true and the reuse skill returns a hotel, use that result.  
4. If condition b is false, evaluate subsequent conditions in order.  

## Verification  
- Confirm condition b is true (train arrival).  
- Ensure the selected hotel matches the validated rule for train arrivals.  

## Constraints / Guardrails  
- Only applicable when condition b is true.  
- Overrides other conditions if b is the first true condition.  
- Does not apply to flights, buses, or cars (condition b is false).  

## Output  
**Yunbo Hotel** when the lead guest arrives by train (condition b is true).
