---
name: HT-ht11-h15
description: |
  Selects Hechuan Hotel based on condition a (meeting starts at 08:59) or delegates to shared logic for conditions c or b.
---

# HT-ht11-h15: Hechuan Hotel Selection with Shared Logic

## Purpose  
Selects the Hechuan Hotel when either condition a (meeting starts at 08:59) is true, or when the shared hotel selection rule (based on conditions c or b) applies.

## When to Use  
- Condition a is true (meeting starts at 08:59 on the day after check-in).  
- The shared hotel selection rule (based on conditions c or b) is applicable.  

## Inputs / Expected Context  
- Condition a (boolean): Whether the meeting starts at 08:59 on the day after check-in.  
- Condition b (boolean): Whether the lead guest's final intercity leg is a train.  
- Condition c (boolean): Whether the booking covers at least three consecutive nights.  
- Condition d (boolean): Whether the arrival time is at or after 22:00 on the check-in date.  
- Condition e (boolean): Whether this is the lead guest's first visit to the destination.  
- Condition f (boolean): Whether at least two people are on the trip.  

## Workflow  
1. Check if condition a is true. If yes, select Hechuan Hotel.  
2. If condition a is false, [reuse skill: hechuan-hotel-selection-based-on-c-or-b | when: (condition c or condition b) is true | provides: selects Hechuan Hotel].  

## Verification  
- Confirm that either condition a is true, or the shared rule (c or b) applies.  
- Ensure the hotel selection aligns with the first true condition in the ordered evaluation.  

## Constraints / Guardrails  
- Only applies when condition a is true or the shared rule (c or b) is applicable.  
- Does not override other conditions (e.g., d, e, f) if they are also true.  
- Assumes the first true condition in the ordered evaluation is a, c, or b.  

## Output  
The contract hotel is **Hechuan Hotel**.
