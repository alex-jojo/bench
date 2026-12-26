---
name: train-arrival-hotel-selection
description: |
  Selects Hechuan Hotel when the lead guest's final intercity leg is a train (condition b is true).
---

# Train Arrival Hotel Selection  

## Purpose  
Selects Hechuan Hotel when the lead guest's final intercity leg is a train (condition b is true).  

## When to Use  
- Condition **b** (train route) is true.  

## Inputs / Expected Context  
- Lead guest's final intercity leg is a train (high-speed or conventional passenger train).  

## Workflow  
1. Evaluate condition **b** (train route).  
2. [reuse skill: train-arrival-hotel-selection when: condition b is true provides: select Hechuan Hotel]  
3. Output **Hechuan Hotel** as the contract hotel.  

## Verification  
- Confirm the lead guest's final intercity leg is a train.  
- Validate the selected hotel matches the feedback for train-based travel.  

## Constraints / Guardrails  
- Only applies when **b** is true (train route).  
- Overrides other conditions (a, c, d, e, f) if **b** is true.  

## Output  
**Hechuan Hotel** (selected when the lead guest's final intercity leg is a train)
