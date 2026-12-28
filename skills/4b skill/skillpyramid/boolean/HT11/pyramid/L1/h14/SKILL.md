---
name: HT-ht11-h14
description: |
  **Skill:**
---

**Skill:**  
If the lead guest's first meeting after check-in starts strictly before 09:00 (condition a is true), the required hotel is **Hechuan Hotel**. This is confirmed by the example where condition a was true, and the correct label was "Hechuan Hotel".  

**Unresolved Alternatives:**  
- If condition a is false, the hotel selection depends on other conditions (e.g., arrival time, train travel, or three-night booking).  
- The mapping of other conditions (e.g., condition b for train arrivals or condition d for late check-in) to hotels remains unverified in this instance.  

**Instance-Specific Guidance:**  
- Prioritize condition a first. If true, select Hechuan Hotel.  
- If condition a is false, evaluate subsequent conditions (e.g., check arrival time for condition d or train travel for condition b).  
- The default (untested) may involve hotels like Qinglan or Yunbo, but requires further data.

# Hechuan Hotel Selection Based on Condition a, c, or b  

## Purpose  
Selects the Hechuan Hotel if condition a (meeting before 09:00) is true, or if conditions c (three-night booking) or b (train arrival) are true.  

## When to Use  
- Condition a (meeting before 09:00) is true.  
- Condition c (booking covers at least three consecutive nights) is true.  
- Condition b (lead guest's final intercity leg is a train) is true.  

## Inputs / Expected Context  
- Condition a (boolean): Whether the meeting starts before 09:00.  
- Condition b (boolean): Whether the lead guest's final intercity leg is a train.  
- Condition c (boolean): Whether the booking covers at least three consecutive nights.  

## Workflow  
1. Check if condition a is true. If yes, select Hechuan Hotel.  
2. If condition a is false, [reuse skill: hechuan-hotel-selection-based-on-c-or-b | when: condition c or b is true | provides: Hechuan Hotel selection for train arrivals or three-night bookings].  

## Verification  
- Confirm that condition a, c, or b is true.  
- Ensure the hotel selection aligns with the first true condition in the ordered evaluation.  

## Constraints / Guardrails  
- Only applies when condition a, c, or b is true.  
- Does not override other conditions (e.g., condition d, e, f) if they are also true.  
- Assumes the first true condition in the ordered evaluation is a, c, or b.  

## Output  
The contract hotel is **Hechuan Hotel**.
