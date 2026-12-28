---
name: hechuan-hotel-selection-based-on-c-or-b
description: |
  Selects Hechuan Hotel when the booking meets either condition c (three consecutive nights) or condition b (train arrival).
---

# Hechuan Hotel Selection Based on Condition c or b  

## Purpose  
Selects the Hechuan Hotel when the booking meets either condition c (three consecutive nights) or condition b (train arrival).  

## When to Use  
- Condition c (booking covers at least three consecutive nights) is true.  
- Condition b (lead guest's final intercity leg is a train) is true.  

## Inputs / Expected Context  
- Condition c (boolean): Whether the booking covers at least three consecutive nights.  
- Condition b (boolean): Whether the lead guest's final intercity leg is a train.  

## Workflow  
[reuse skill: hechuan-hotel-selection-based-on-c-or-b | when: condition c or b is true | provides: select Hechuan Hotel]

## Verification  
- Confirm that either condition c or condition b is true.  
- Ensure the hotel selection aligns with the first true condition in the ordered evaluation.  

## Constraints / Guardrails  
- Only applies when condition c or condition b is true.  
- Does not override other conditions (e.g., condition a, d, e, f) if they are also true.  
- Assumes the first true condition in the ordered evaluation is c or b.  

## Output  
The contract hotel is **Hechuan Hotel**.
