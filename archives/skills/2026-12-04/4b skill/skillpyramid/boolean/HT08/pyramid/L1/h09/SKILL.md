---
name: HT-ht08-h09
description: |
  Select Qinglan Hotel when condition a is true, with a fallback to train-arrival-to-yunbo-hotel when condition b is true and a is false
---

# HT-ht08-h09: Qinglan Hotel for Early Meetings

## Purpose  
Select Qinglan Hotel when condition a (early meeting) is true, with a fallback to Yunbo Hotel for train arrivals when condition a is false.

## When to Use  
- When condition a (meeting before 09:00) is true  
- When condition b (train arrival) is true and condition a is false  

## Inputs / Expected Context  
- Condition a (meeting at 08:59) is true  
- Condition b (train arrival) may be true or false  
- Other conditions (c, d, e, f) are evaluated if a and b are false  

## Workflow  
1. Check if condition a (meeting starts strictly before 09:00) is true.  
2. If true, select **Qinglan Hotel**.  
3. If false, check if condition b (train arrival) is true.  
4. If true, [reuse skill: train-arrival-to-yunbo-hotel | when: condition b is true | provides: Yunbo Hotel selection].  
5. If false, evaluate remaining conditions (c, d, e, f) in order.  

## Verification  
- Confirm condition a is true (meeting at 08:59) and select Qinglan Hotel.  
- Verify condition b is true (train arrival) and condition a is false, then use Yunbo Hotel via reuse.  

## Constraints / Guardrails  
- Only applicable when condition a is true or condition b is true and a is false.  
- Overrides other conditions only when a is false and b is true.  
- Does not apply to flights, buses, or cars (condition b is false).  

## Output  
**Qinglan Hotel** when condition a is true; **Yunbo Hotel** when condition b is true and a is false.
