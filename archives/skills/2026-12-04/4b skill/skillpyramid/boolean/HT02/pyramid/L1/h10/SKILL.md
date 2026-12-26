---
name: HT-ht02-h10
description: |
  **Skill:**
---

**Skill:**  
If the lead guest's final intercity leg is a train (condition **b** is true), the hotel is **Hechuan Hotel**.  

**Explanation:**  
In the given example, the lead guest takes a high-speed train (train = **b** is true), and the correct hotel is **Hechuan Hotel**. This aligns with the first true condition (**b**) overriding other criteria.  

**Unresolved Alternatives:**  
- If **d** (arrival after 22:00) is true and **b** is false, the hotel might be **Qinglan Hotel** (unconfirmed).  
- If **c** (three nights) is true and **b** is false, the hotel could be **Yunbo Hotel** (unconfirmed).  

**Instance-Specific Guidance:**  
- **Condition b** (train) directly maps to **Hechuan Hotel** in this case.  
- **Condition d** (arrival after 22:00) is also true but not the first true condition, so it does not override **b**.  
- **e** (first visit) and **f** (multiple people) are false and do not influence the decision here.  

**Supporting Trajectory ID:** H10.

# Select Hechuan Hotel for Train Arrival

## Purpose
Determine the contract hotel as Hechuan Hotel when the first true condition is b (train arrival).

## When to Use
- When condition b (train) is true and is the first valid condition in the evaluation sequence.

## Inputs / Expected Context
- Condition b: Lead guest's final intercity leg is a train.
- Other conditions (a, c, d, e, f) are either false or not evaluated first.

## Workflow
1. Check if condition a is true (meeting before 09:00). If true, [reuse skill: select-songting-for-meeting-before-0900 | when: condition a is true | provides: Songting Hotel].
2. If condition a is false, check if condition b is true (train arrival). If true, select Hechuan Hotel.
3. If condition b is false, delegate to other conditions or the default.

## Verification
- Confirm the lead guest's final intercity leg is a train (condition b).
- Ensure no higher-priority condition (a, c, d, e, f) is true and overrides b.
- Validate that the reuse reference to select-songting-for-meeting-before-0900 is only triggered when condition a is true and evaluated first.

## Constraints / Guardrails
- Only applies when condition b is true and is the first valid condition in the evaluation sequence.
- Does not override other conditions if they are true and evaluated first.
- Assumes the lead guest's final intercity leg is a train (condition b).

## Output
Hechuan Hotel
