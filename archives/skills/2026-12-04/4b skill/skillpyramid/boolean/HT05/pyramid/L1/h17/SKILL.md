---
name: HT-ht05-h17
description: |
  Selects Yunbo Hotel when the lead guest's final intercity leg is not a train (condition b is false) and the meeting starts before 09:00 on the morning after check-in (condition a is true).
---

# HT-HT05-H17: Yunbo Hotel Selection Logic

## Purpose
Selects Yunbo Hotel when the lead guest's final intercity leg is not a train (condition b is false) and the meeting starts before 09:00 on the morning after check-in (condition a is true).

## When to Use
When **b = false** (not a train arrival) and **a = true** (meeting before 09:00), select Yunbo Hotel. If **b = true**, delegate to the train-arrival-hechuan skill.

## Inputs / Expected Context
- Condition b: False (not a train arrival)  
- Condition a: True (meeting before 09:00)  
- Other conditions (c, d, e, f) may be true or false, but **b** takes precedence when true

## Workflow
1. Evaluate if condition b (train arrival) is true  
   [reuse skill: train-arrival-hechuan | when: condition b is true | provides: Hechuan Hotel]  
2. If condition b is false, check if condition a (meeting before 09:00) is true  
3. If condition a is true, select Yunbo Hotel  
4. If condition a is false, delegate to other conditions or default

## Verification
- Confirm the lead guest's final intercity leg is a train (train, high-speed train, conventional passenger train)  
- Verify the selected hotel matches Hechuan Hotel when **b = true** or Yunbo Hotel when **b = false** and **a = true**

## Constraints / Guardrails
- Only applies when **b = false** and **a = true**  
- Takes precedence over other conditions (c, d, e, f) when **b = true**  
- Does not conflict with other conditions that may also be true  

## Output
Yunbo Hotel (when **b = false** and **a = true**) or Hechuan Hotel (when **b = true**)
