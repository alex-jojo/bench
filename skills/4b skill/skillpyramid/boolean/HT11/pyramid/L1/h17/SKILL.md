---
name: HT-ht11-h17
description: |
  Selects the contract hotel based on condition a using the shared Hechuan Hotel selection logic for conditions c or b.
---

# HT-ht11-h17: Hotel Selection Based on Condition a

## Purpose  
Determines the contract hotel when condition a is true, using the shared Hechuan Hotel selection logic for conditions c or b.

## When to Use  
- Condition a is true (meeting starts strictly before 09:00 on the day after check-in).  
- The shared Hechuan Hotel selection logic (conditions c or b) is also applicable.  

## Inputs / Expected Context  
- Condition a (boolean): Whether the meeting starts before 09:00 on the day after check-in.  
- Condition c (boolean): Whether the booking covers at least three consecutive nights.  
- Condition b (boolean): Whether the lead guest's final intercity leg is a train.  

## Workflow  
1. Check if condition a is true. If yes:  
   a. [reuse skill: hechuan-hotel-selection-based-on-c-or-b | when: condition c or b is true | provides: Hechuan Hotel selection]  
   b. If condition c or b is true, the Hechuan Hotel is selected via the shared logic.  
   c. If neither c nor b is true, default to other hotel selection rules.  
2. If condition a is false, follow standard hotel selection logic.  

## Verification  
- Confirm condition a is true and that the shared logic (c or b) applies.  
- Ensure the hotel selection aligns with the first true condition in the ordered evaluation.  

## Constraints / Guardrails  
- Only applies when condition a is true.  
- The shared logic (c or b) takes precedence if applicable.  
- Does not override other conditions (e.g., d, e, f) if they are also true.  

## Output  
The contract hotel is **Hechuan Hotel** when conditions c or b are true and condition a is also true.
