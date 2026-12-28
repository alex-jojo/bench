---
name: HT-ht11-h08
description: |
  Selects Hechuan Hotel when the lead guest's final intercity leg is a train (condition b), delegating to the shared hotel selection logic.
---

# HT-ht11-h08: Hechuan Hotel Selection for Train Arrival

## Purpose  
Selects Hechuan Hotel when the lead guest's final intercity leg is a train (condition b), delegating to the shared hotel selection logic.

## When to Use  
- The lead guest's final intercity leg is a train (condition b).  
- The first true condition in the ordered evaluation is condition b.  

## Inputs / Expected Context  
- Condition b (boolean): Whether the lead guest's final intercity leg is a train.  
- Condition c (boolean): Whether the booking covers at least three consecutive nights.  
- Other conditions (a, d, e, f) as defined in the task rules.  

## Workflow  
[reuse skill: hechuan-hotel-selection-based-on-c-or-b | when: condition b is true | provides: Hechuan Hotel selection for condition c or b]  
1. Delegates to the shared hotel selection logic for conditions c or b.  
2. The shared skill evaluates the first true condition (c or b) and selects Hechuan Hotel.  

## Verification  
- Confirm that condition b is true and the shared skill selects Hechuan Hotel.  
- Ensure the first true condition in the ordered evaluation is condition b.  

## Constraints / Guardrails  
- Only applies when condition b is true.  
- Does not override other conditions (e.g., condition a, d, e, f) if they are also true.  
- Assumes the shared skill correctly evaluates conditions c or b.  

## Output  
The contract hotel is **Hechuan Hotel**.
