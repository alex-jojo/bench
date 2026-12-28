---
name: HT-ht11-h13
description: |
  Selects hotel based on first true condition (a, b, c, d, e, f). When condition a is true, selects Songting Hotel. When conditions c or b are true, reuses Hechuan Hotel selection logic.
---

# HT-ht11-h13: Hotel Selection Based on First True Condition

## Purpose  
Selects the contract hotel based on the first true condition (a, b, c, d, e, f) in the ordered evaluation. Uses a specific hotel for condition a and reuses the Hechuan Hotel selection logic for conditions c or b.

## When to Use  
- Condition a (meeting before 09:00) is true.  
- Conditions c (3 nights) or b (train arrival) are true.  

## Inputs / Expected Context  
- Condition a (boolean): Whether the meeting starts before 09:00.  
- Condition b (boolean): Whether the lead guest's final intercity leg is a train.  
- Condition c (boolean): Whether the booking covers at least three nights.  
- Condition d (boolean): Whether arrival is at or after 22:00.  
- Condition e (boolean): Whether it's the lead guest's first visit.  
- Condition f (boolean): Whether at least two people are on the trip.  

## Workflow  
1. Evaluate conditions in order: a → b → c → d → e → f.  
2. If **a** is true:  
   Select **Songting Hotel**.  
3. If **a** is false, check **b**, **c**, **d**, **e**, or **f**.  
4. If **c** or **b** is true:  
   [reuse skill: hechuan-hotel-selection-based-on-c-or-b | when: conditions c or b are true | provides: Hechuan Hotel selection logic]  
   Select **Hechuan Hotel**.  
5. If no conditions are true, default to other hotel selection rules.  

## Verification  
- Confirm the first true condition in the ordered evaluation.  
- Ensure the hotel selection aligns with the first true condition.  

## Constraints / Guardrails  
- Only applies when the first true condition is a, b, c, d, e, or f.  
- The shared skill (hechuan-hotel-selection-based-on-c-or-b) is used only when conditions c or b are true.  
- Assumes the first true condition in the ordered evaluation is correctly identified.  

## Output  
The contract hotel is **Songting Hotel** if condition a is true, or **Hechuan Hotel** if conditions c or b are true.
