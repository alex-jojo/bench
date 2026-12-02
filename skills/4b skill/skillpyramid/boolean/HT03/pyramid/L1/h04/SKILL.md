---
name: HT-ht03-h04
description: |
  **Skill:**
---

**Skill:**  
The correct hotel is determined by the first true condition among **a, b, c, d, e, f**. When condition **b** (train) is true, delegate to the train-arrival-hotel-selection skill.

## Purpose  
Determine the contract hotel based on the first true condition among a, b, c, d, e, f. When condition **b** (train) is true, delegate to the train-arrival-hotel-selection skill.

## When to Use  
- The first true condition among a, b, c, d, e, f is evaluated.  
- Specifically, when condition **b** (train) is true.  

## Inputs / Expected Context  
- Lead guest's final intercity leg (train, high-speed train, or conventional passenger train).  
- Arrival timing and other conditions (a, c, d, e, f) as per the task rules.  

## Workflow  
1. Evaluate condition **a**, **b**, **c**, **d**, **e**, **f** in order.  
2. If condition **b** (train) is true:  
   [reuse skill: train-arrival-hotel-selection | when: condition b is true | provides: Hechuan Hotel]  
3. If condition **b** is false, proceed to evaluate the next true condition (a, c, d, e, f) in order.  
4. Use the first true condition to determine the hotel.  

## Verification  
- Confirm the lead guest's final intercity leg is a train.  
- Validate the selected hotel matches the feedback for train-based travel.  

## Constraints / Guardrails  
- Only applies when **b** is true (train route).  
- Overrides other conditions (a, c, d, e, f) if **b** is true.  

## Output  
**Hechuan Hotel** (selected when the lead guest's final intercity leg is a train) or the hotel determined by the first true condition among a, b, c, d, e, f.
