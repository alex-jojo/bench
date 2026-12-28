---
name: HT-ht11-h11
description: |
  Selects the contract hotel based on the first true condition among a, d, and c, with a reuse reference to the shared Hechuan Hotel selection logic for conditions c or b.
---

# HT-ht11-h11 Hotel Selection

## Purpose  
Selects the contract hotel based on the first true condition among a, d, and c, with a reuse reference to the shared Hechuan Hotel selection logic for conditions c or b.

## When to Use  
- Condition a (meeting before 09:00) AND (b OR c)  
- Condition d (arrival after 22:00) AND (e OR f)  
- Condition c (booking ≥3 nights) AND (d OR e)  
- Shared Hechuan Hotel selection logic for conditions c or b

## Inputs / Expected Context  
- Condition a (boolean): Whether the meeting starts before 09:00.  
- Condition b (boolean): Whether the lead guest's final intercity leg is a train.  
- Condition c (boolean): Whether the booking covers at least three consecutive nights.  
- Condition d (boolean): Whether the arrival is at or after 22:00.  
- Condition e (boolean): Whether the lead guest is visiting for the first time.  
- Condition f (boolean): Whether at least two people are on the trip.  

## Workflow  
1. [reuse skill: hechuan-hotel-selection-based-on-c-or-b | when: (c OR b) | provides: Hechuan Hotel selection]  
   - If conditions c or b are true, select Hechuan Hotel.  
2. If the above is false, check condition a (meeting before 09:00) AND (b OR c).  
   - If true, select based on this condition.  
3. If the above is false, check condition d (arrival after 22:00) AND (e OR f).  
   - If true, select Yunbo Hotel.  
4. If all conditions are false, default to other hotel selection rules.  

## Verification  
- Confirm that the first true condition in the ordered evaluation is applied.  
- Ensure the reuse reference to the shared skill is correctly triggered when conditions c or b are true.  

## Constraints / Guardrails  
- The shared skill only applies when conditions c or b are true.  
- The first true condition in the ordered evaluation takes precedence.  
- The reuse reference does not override other conditions (e.g., a, d, e, f) if they are also true.  

## Output  
The contract hotel is **Hechuan Hotel** if conditions c or b are true, otherwise based on the first true condition among a, d, and c.
