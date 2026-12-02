---
name: HT-ht08-h08
description: |
  **Skill:** When condition **a** (meeting starts before 09:00) is true, the hotel is **Hechuan Hotel**. Overrides are handled via reuse references for train arrivals.
---

# HT-HT08-H08 - Hechuan Hotel with Train Override

## Purpose  
Select Hechuan Hotel when condition a is true, but delegate to Yunbo Hotel when condition b (train arrival) is also true.

## When to Use  
- When condition a is true and condition b is false  
- When condition b is true (overrides condition a)  
- When condition a is the first valid condition in the evaluation sequence  

## Inputs / Expected Context  
- Condition a (meeting before 09:00) is true  
- Condition b (train arrival) may be true or false  
- Other conditions (c, d, e, f) are either false or secondary  

## Workflow  
1. Check if condition b (train arrival) is true.  
2. [reuse skill: train-arrival-to-yunbo-hotel | when: condition b is true | provides: Yunbo Hotel selection]  
3. If false, check if condition a (meeting before 09:00) is true.  
4. If true, select **Hechuan Hotel** as the contract hotel.  
5. If false, evaluate condition c (3-night booking) and proceed to the next condition.  

## Verification  
- Confirm condition b is true (train arrival) and the reuse reference is triggered.  
- Verify condition a is true and the hotel is Hechuan when b is false.  

## Constraints / Guardrails  
- Only applies when condition a is true and condition b is false.  
- Overrides condition a when condition b is true.  
- Does not apply to flights, buses, or cars (condition b is false).  

## Output  
**Hechuan Hotel** when condition a is true and condition b is false. **Yunbo Hotel** when condition b is true (via reuse reference).
