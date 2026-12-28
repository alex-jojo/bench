---
name: HT-ht11-h20
description: |
  **Skill:** When the lead guest arrives by train (condition b is true), the hotel is **Hechuan Hotel**.
---

# Hechuan Hotel Selection for Train Arrival  

## Purpose  
Selects Hechuan Hotel when the lead guest's final intercity leg is a train (condition b is true).  

## When to Use  
- Condition b (lead guest's final intercity leg is a train) is true.  

## Inputs / Expected Context  
- Condition b (boolean): Whether the lead guest's final intercity leg is a train.  
- Condition c (boolean): Whether the booking covers at least three consecutive nights.  
- Condition d (boolean): Whether the arrival time meets the cutoff (22:00 on check-in date).  
- Condition e (boolean): Whether it's the lead guest's first visit to the destination.  
- Condition f (boolean): At least two people are on the trip.  

## Workflow  
[reuse skill: hechuan-hotel-selection-based-on-c-or-b | when: condition b is true | provides: Hechuan Hotel selection based on condition c or b]  

## Verification  
- Confirm that condition b is true.  
- Ensure the hotel selection aligns with the first true condition in the ordered evaluation.  

## Constraints / Guardrails  
- Only applies when condition b is true.  
- Does not override other conditions (e.g., condition a, d, e, f) if they are also true.  
- Assumes the first true condition in the ordered evaluation is b.  

## Output  
The contract hotel is **Hechuan Hotel**.
