---
name: HT-ht11-h02
description: |
  Determines the contract hotel based on the first true condition in the ordered evaluation, with a reuse reference to the shared Hechuan Hotel selection logic for conditions c or b.
---

# HT-ht11-h02: Hotel Selection for First-Time Visitor with Late Arrival

## Purpose  
Selects the contract hotel based on the first true condition in the ordered evaluation, with a reuse reference to the shared Hechuan Hotel selection logic for conditions c or b.

## When to Use  
- The lead guest is traveling alone (f = false).  
- The trip involves a first-time visit (e = true).  
- The arrival is after 22:00 (d = true).  
- The final intercity leg is not a train (b = false).  
- The booking does not cover three consecutive nights (c = false).  

## Inputs / Expected Context  
- Condition a (boolean): Whether the meeting starts before 09:00.  
- Condition b (boolean): Whether the final intercity leg is a train.  
- Condition c (boolean): Whether the booking covers three consecutive nights.  
- Condition d (boolean): Whether the arrival is at or after 22:00.  
- Condition e (boolean): Whether it's the lead guest's first visit.  
- Condition f (boolean): Whether at least two people are on the trip.  

## Workflow  
1. [reuse skill: hechuan-hotel-selection-based-on-c-or-b | when: condition c or b is true | provides: Hechuan Hotel selection logic]  
2. If the above skill is not triggered (conditions c or b are false), check if condition d is true (arrival after 22:00).  
3. If condition d is true, default to Qinglan Hotel.  
4. If none of the above conditions are true, default to other hotel selection rules.  

## Verification  
- Confirm that the shared skill is used when conditions c or b are true.  
- Ensure the default rule is applied when the first true condition is d.  
- Validate that the hotel selection aligns with the first true condition in the ordered evaluation.  

## Constraints / Guardrails  
- The shared skill only applies when conditions c or b are true.  
- The default rule is used when the first true condition is d.  
- Assumes the first true condition in the ordered evaluation is d.  

## Output  
The contract hotel is **Qinglan Hotel** when the first true condition is d (arrival after 22:00) and conditions c and b are false.
