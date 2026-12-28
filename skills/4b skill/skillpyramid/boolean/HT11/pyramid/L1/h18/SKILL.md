---
name: HT-ht11-h18
description: |
  **Skill:**
---

**Skill:**  
Selects the contract hotel based on the lead guest's travel conditions and destination-specific rules.

# HT-ht11-h18 Hotel Selection

## Purpose  
Selects the contract hotel based on the lead guest's travel conditions and destination-specific rules.

## When to Use  
- Condition b (train arrival) is true.  
- Condition c (three consecutive nights) is true.  
- Condition d (arrival at or after 22:00) is true.  
- Condition a (meeting before 09:00) is false.  
- Condition e (first visit) is false.  
- Condition f (multiple travelers) is false.  

## Inputs / Expected Context  
- Condition b (boolean): Whether the lead guest's final intercity leg is a train.  
- Condition c (boolean): Whether the booking covers at least three consecutive nights.  
- Condition d (boolean): Whether the arrival is at or after 22:00 on the check-in date.  
- Condition a (boolean): Whether the meeting starts before 09:00.  
- Condition e (boolean): Whether the lead guest is visiting for the first time.  
- Condition f (boolean): Whether at least two people are on the trip.  

## Workflow  
1. [reuse skill: hechuan-hotel-selection-based-on-c-or-b | when: condition c or b is true | provides: Hechuan Hotel selection]  
2. If the reuse skill does not apply (i.e., neither condition c nor b is true):  
   a. Check condition a (meeting before 09:00). If true, select based on meeting timing.  
   b. Check condition d (arrival at or after 22:00). If true, select based on late arrival.  
   c. Check condition e (first visit). If false, select based on prior visit rules.  
   d. Check condition f (multiple travelers). If false, select based on single traveler rules.  

## Verification  
- Confirm that the hotel selection aligns with the first true condition in the ordered evaluation.  
- Ensure the reuse reference correctly delegates to the shared skill when conditions c or b are true.  

## Constraints / Guardrails  
- Only applies when conditions c or b are true.  
- Does not override other conditions (e.g., a, d, e, f) if they are also true.  
- Assumes the first true condition in the ordered evaluation is c or b.  

## Output  
The contract hotel is selected based on the lead guest's travel conditions and destination-specific rules.
