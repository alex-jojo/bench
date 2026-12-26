---
name: HT-ht08-h19
description: |
  **Skill:** Select Hechuan Hotel when condition a (meeting before 09:00) is true, with overrides for train arrivals via reuse references.
---

# HT-ht08-h19 - Hechuan Hotel Selection

## Purpose  
Select Hechuan Hotel when condition a (meeting before 09:00) is true, with overrides for train arrivals via reuse references.

## When to Use  
- When the lead guest’s meeting starts strictly before 09:00 on the morning after check-in  
- When condition b (train arrival) is false and condition a is true  

## Inputs / Expected Context  
- Condition a (meeting before 09:00) is true  
- Condition b (train arrival) is false  
- Other conditions (c, d, e, f) are either false or secondary  

## Workflow  
1. Check if condition b (train arrival) is true.  
2. [reuse skill: train-arrival-to-yunbo-hotel | when: condition b is true | provides: Yunbo Hotel selection]  
3. If false, check if condition a (meeting before 09:00) is true.  
4. If true, select **Hechuan Hotel**.  
5. If false, evaluate remaining conditions (c, d, e, f) in order.  

## Verification  
- Confirm condition b is false and condition a is true.  
- Ensure the selected hotel matches the validated rule for condition a.  

## Constraints / Guardrails  
- Only applicable when condition b is false and condition a is true.  
- Overrides for train arrivals handled via reuse reference.  
- Does not apply to flights, buses, or cars (condition b is false).  

## Output  
**Hechuan Hotel** when condition a is true and condition b is false.
