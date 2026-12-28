---
name: HT-ht11-h05
description: |
  Selects the hotel based on condition a (meeting before 09:00) and delegates to the shared Hechuan selection logic when applicable.
---

# HT-ht11-h05: Hotel Selection Based on Condition a

## Purpose  
Selects the hotel based on condition a (meeting before 09:00) and delegates to the shared Hechuan selection logic when applicable.

## When to Use  
- Condition a is true (meeting starts strictly before 09:00 on the day after check-in).  
- If condition c (3 nights) or condition b (train arrival) is also true, delegates to the shared Hechuan selection logic.

## Inputs / Expected Context  
- Condition a (boolean): Whether the meeting starts before 09:00 on the day after check-in.  
- Condition c (boolean): Whether the booking covers at least three consecutive nights.  
- Condition b (boolean): Whether the lead guest's final intercity leg is a train.  

## Workflow  
1. Check if condition a is true. If yes:  
   a. Check if conditions c or b are true.  
   b. [reuse skill: hechuan-hotel-selection-based-on-c-or-b | when: conditions c or b are true | provides: Hechuan Hotel selection based on c or b]  
   c. If conditions c or b are false, proceed with the default hotel selection.  
2. If condition a is false, follow other hotel selection rules.

## Verification  
- Confirm that condition a is true and the reuse of hechuan-hotel-selection-based-on-c-or-b is applied when conditions c or b are also true.  
- Ensure the hotel selection aligns with the first true condition in the ordered evaluation.

## Constraints / Guardrails  
- Only applies when condition a is true.  
- Delegates to the hechuan-hotel-selection-based-on-c-or-b skill only when conditions c or b are true.  
- Does not override other conditions (e.g., d, e, f) if they are also true.  

## Output  
The contract hotel is determined by the first true condition (a, c, or b), with Hechuan Hotel selected when conditions c or b are true and a is also true.
