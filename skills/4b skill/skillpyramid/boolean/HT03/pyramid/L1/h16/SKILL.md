---
name: HT-ht03-h16
description: |
  Selects Hechuan Hotel when the booking covers at least three consecutive nights (c = true) and the lead guest is visiting the city for the first time (e = true), overriding this logic if condition b (train) is true.
---

# HT-ht03-h16 Rewritten

## Purpose  
Selects Hechuan Hotel when the booking covers at least three consecutive nights (c = true) and the lead guest is visiting the city for the first time (e = true). Overrides this logic if condition b (train) is true.

## When to Use  
- Condition **c** (3 consecutive nights) is true.  
- Condition **e** (first visit) is true.  
- **Condition b (train)** is false.  

## Inputs / Expected Context  
- Booking covers at least three consecutive nights (c = true).  
- Lead guest is visiting the city for the first time (e = true).  
- Lead guest's final intercity leg is **not** a train (b = false).  

## Workflow  
1. Evaluate condition **b** (train route).  
   [reuse skill: train-arrival-hotel-selection | when: b is true | provides: Hechuan Hotel]  
2. If **b** is true, delegate to the train-arrival-hotel-selection skill.  
3. If **b** is false, evaluate condition **c** (3 consecutive nights).  
4. If **c** is true, evaluate condition **e** (first visit).  
5. If both **c** and **e** are true, select **Hechuan Hotel**.  

## Verification  
- Confirm the lead guest's final intercity leg is **not** a train (b = false).  
- Validate the selected hotel matches the feedback for train-based travel (Hechuan Hotel) when applicable.  

## Constraints / Guardrails  
- Only applies when **b** is false (train route is not the final leg).  
- Overrides other conditions (a, c, d, e, f) only if **b** is false.  
- Ensures the correct hotel is selected based on the first true condition in the evaluation order.  

## Output  
**Hechuan Hotel** (selected when **c** and **e** are true, and **b** is false).
