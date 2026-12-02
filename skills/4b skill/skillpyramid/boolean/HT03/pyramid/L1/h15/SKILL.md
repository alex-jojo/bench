---
name: HT-ht03-h15
description: |
  Selects Songting Hotel when a meeting starts before 09:00 on the day after check-in, with a reuse reference to train-arrival-hotel-selection for train-based travel.
---

# HT-ht03-h15: Meeting Before 09:00 Hotel Selection

## Purpose  
Selects Songting Hotel when a meeting starts strictly before 09:00 on the day after check-in (condition a = true). Overrides other conditions if a is true.

## When to Use  
- Condition **a** (meeting before 09:00) is true.  
- If condition **b** (train route) is also true, delegates to train-arrival-hotel-selection.

## Inputs / Expected Context  
- Lead guest's meeting starts before 09:00 on the day after check-in (a = true).  
- Lead guest's final intercity leg is a train (b = true) when applicable.

## Workflow  
1. Evaluate condition **a** (meeting before 09:00).  
2. If **a** is true:  
   a. Check if **b** (train route) is also true.  
   b. If **b** is true:  
      i. [reuse skill: train-arrival-hotel-selection | when: train route | provides: Hechuan Hotel]  
   c. If **b** is false:  
      i. Output **Songting Hotel**.  
3. If **a** is false, delegate to other conditions.

## Verification  
- Confirm the meeting starts before 09:00 (a = true).  
- Validate the selected hotel matches the feedback for a = true (Songting) or train-based travel (Hechuan).

## Constraints / Guardrails  
- Only applies when **a** is true.  
- Overrides other conditions (b, c, d, e, f) if **a** is true.  
- Triggers train-arrival-hotel-selection only if **b** is also true.

## Output  
**Songting Hotel** (when a = true and b = false) or **Hechuan Hotel** (when a = true and b = true).
