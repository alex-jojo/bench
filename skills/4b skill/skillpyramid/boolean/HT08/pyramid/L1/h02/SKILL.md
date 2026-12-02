---
name: HT-ht08-h02
description: |
  Select Songting Hotel when condition a is true, with priority to train arrival rule via reuse
---

# HT-ht08-h02 - Hotel Selection for Early Meeting

## Purpose  
Select Songting Hotel when the first meeting starts before 09:00 on the day after check-in (condition a is true), with a fallback to train arrival rule when applicable.

## When to Use  
- When condition a (early meeting) is true  
- When condition b (train arrival) is false but condition a is true  
- When condition b is true and condition a is false (reuses train-arrival-to-yunbo-hotel)

## Inputs / Expected Context  
- Condition a (early meeting) is true  
- Condition b (train arrival) is either true or false  
- Other conditions (c, d, e, f) are either false or secondary  

## Workflow  
1. Check if condition b (train arrival) is true.  
   - If true, [reuse skill: train-arrival-to-yunbo-hotel | when: condition b is true | provides: Yunbo Hotel].  
2. Else, check if condition a (early meeting) is true.  
   - If true, select **Songting Hotel**.  
3. Else, evaluate condition d (arrival after 22:00), e (first visit), and f (multiple guests) as per original logic.  

## Verification  
- Confirm condition b is true (train arrival) and reuse train-arrival-to-yunbo-hotel.  
- Ensure condition a is true and Songting Hotel is selected when applicable.  
- Validate other conditions (d, e, f) are evaluated in sequence.  

## Constraints / Guardrails  
- Only applies when condition a is true.  
- Overrides condition a when condition b is true and is the first valid criterion.  
- Does not interfere with other conditions (c, d, e, f) when applicable.  

## Output  
**Songting Hotel** when condition a is true and condition b is false.  
**Yunbo Hotel** when condition b is true and is the first valid criterion.
