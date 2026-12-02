---
name: HT-ht03-h07
description: |
  Selects hotel based on first true condition (a, b, c, d, e, f), prioritizing condition b (train arrival) via reuse of train-arrival-hotel-selection.
---

# HT-ht03-h07 (Rewritten)

## Purpose  
Select the hotel based on the first true condition (a, b, c, d, e, f), with priority given to condition b (train arrival) via reuse of the train-arrival-hotel-selection skill.

## When to Use  
- Condition **a** is true (meeting before 09:00 on the day after check-in).  
- Condition **b** is false (not a train arrival).  

## Inputs / Expected Context  
- Lead guest's first meeting time and check-in date.  
- Lead guest's final intercity leg (train or not).  

## Workflow  
1. Evaluate condition **b** (train arrival).  
   [reuse skill: train-arrival-hotel-selection | when: condition b is true | provides: Hechuan Hotel]  
2. If condition **b** is false, evaluate condition **a** (meeting before 09:00 on the day after check-in).  
3. If condition **a** is true, select **Qinglan Hotel**.  
4. If condition **a** is false, check conditions **c**, **d**, **e**, and **f** in order.  

## Verification  
- Confirm the lead guest's first meeting time and check-in date.  
- Validate the selected hotel matches the feedback for the applicable condition.  

## Constraints / Guardrails  
- Only applies when **b** is false and **a** is true (or other conditions are true).  
- Overrides other conditions (c, d, e, f) if **a** is true.  

## Output  
**Qinglan Hotel** (when condition a is true and condition b is false).  
**Hechuan Hotel** (when condition b is true, via reuse of train-arrival-hotel-selection).
