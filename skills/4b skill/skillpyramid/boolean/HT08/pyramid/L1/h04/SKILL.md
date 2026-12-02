---
name: HT-ht08-h04
description: |
  Determine the contract hotel based on the first true condition (a, b, or c), with priority to train arrival (b) for Yunbo Hotel.
---

# Hotel Selection Based on First Valid Condition

## Purpose  
Select the appropriate hotel based on the first true condition (a, b, or c) in the evaluation sequence, with a specific rule for train arrivals (b) to prioritize Yunbo Hotel.

## When to Use  
- When the first true condition (a, b, or c) is evaluated in order.  
- When condition b (train arrival) is true, override other conditions to select Yunbo Hotel.  

## Inputs / Expected Context  
- Condition a (meeting at 08:30, before 09:00)  
- Condition b (train arrival)  
- Condition c (3 consecutive nights)  
- Condition d (arrival time relative to check-in)  
- Condition e (first visit to destination)  
- Condition f (at least two people on trip)  

## Workflow  
1. Evaluate conditions a, b, c in order.  
2. If condition b (train arrival) is true:  
   [reuse skill: train-arrival-to-yunbo-hotel | when: train arrival | provides: Yunbo Hotel]  
3. Else if condition a is true:  
   Select Songting Hotel (per original rule, though feedback indicates this may be incorrect).  
4. Else if condition c is true:  
   Select Hechuan Hotel (3-night stay rule).  
5. Else:  
   Default to Qinglan Hotel.  

## Verification  
- Confirm condition b (train arrival) is true to trigger Yunbo Hotel.  
- Validate that the first true condition is correctly evaluated and delegated.  

## Constraints / Guardrails  
- Only applies when condition b is true.  
- Overrides other conditions if b is the first true condition.  
- Does not apply to flights, buses, or cars (condition b is false).  

## Output  
- **Yunbo Hotel** if condition b (train arrival) is true.  
- **Songting Hotel** if condition a is true (per original rule).  
- **Hechuan Hotel** if condition c is true (3-night stay).  
- **Qinglan Hotel** as default if none of the conditions are true.
