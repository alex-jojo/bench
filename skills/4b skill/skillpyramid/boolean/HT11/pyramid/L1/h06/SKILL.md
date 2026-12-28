---
name: HT-ht11-h06
description: |
  Selects Hechuan Hotel when the lead guest's final intercity leg is a train (condition b) or the booking covers at least three consecutive nights (condition c), delegating to the shared hotel selection logic.
---

# HT-ht11-h06: Hechuan Hotel Selection for Train Arrival or 3-Night Stay

## Purpose  
Selects Hechuan Hotel when the lead guest's final intercity leg is a train (condition b) or the booking covers at least three consecutive nights (condition c), delegating to the shared hotel selection logic.

## When to Use  
- Condition b (lead guest's final intercity leg is a train) is true.  
- Condition c (booking covers at least three consecutive nights) is true.  

## Inputs / Expected Context  
- Condition b (boolean): Whether the lead guest's final intercity leg is a train.  
- Condition c (boolean): Whether the booking covers at least three consecutive nights.  

## Workflow  
1. [reuse skill: hechuan-hotel-selection-based-on-c-or-b | when: (condition c OR condition b) is true | provides: Hechuan Hotel selection logic]  
2. The shared skill evaluates conditions c and b in order, selecting Hechuan Hotel if either is true.  

## Verification  
- Confirm that either condition c or condition b is true.  
- Ensure the hotel selection aligns with the first true condition in the ordered evaluation.  

## Constraints / Guardrails  
- Only applies when condition c or condition b is true.  
- Does not override other conditions (e.g., condition a, d, e, f) if they are also true.  
- Assumes the first true condition in the ordered evaluation is c or b.  

## Output  
The contract hotel is **Hechuan Hotel**.
