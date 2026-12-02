---
name: HT-ht08-h06
description: |
  Select Songting Hotel for three-night stays, with override for train arrivals via reuse reference.
---

# HT-HT08-H06: Three-Night Stay Hotel Selection

## Purpose  
Select Songting Hotel for three-night stays, with override for train arrivals via reuse reference.

## When to Use  
- When condition c (three consecutive nights) is true  
- When condition b (train arrival) is true and evaluated first  

## Inputs / Expected Context  
- Condition c (three consecutive nights) is true  
- Condition b (train arrival) may be true or false  
- Other conditions (a, d, e, f) are either false or secondary  

## Workflow  
1. Check if condition b (train arrival) is true.  
   [reuse skill: train-arrival-to-yunbo-hotel | when: condition b is true | provides: Yunbo Hotel]  
2. If condition b is false, check if condition c (three consecutive nights) is true.  
3. If condition c is true, select **Songting Hotel** as the contract hotel.  
4. If condition c is false, proceed to other conditions or default.  

## Verification  
- Confirm condition b is false and condition c is true.  
- Ensure the selected hotel matches the validated rule for three-night stays.  

## Constraints / Guardrails  
- Only applies when condition b is false and condition c is true.  
- Overrides other conditions if condition b is the first true criterion.  
- Does not apply to flights, buses, or cars (condition b is false).  

## Output  
**Songting Hotel** when condition c is true and condition b is false.  
**Yunbo Hotel** when condition b is true (via reuse reference).
