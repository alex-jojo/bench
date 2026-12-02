---
name: HT-ht03-h20
description: |
  Reuses the train-arrival-hotel-selection skill to select Hechuan Hotel when the lead guest's final intercity leg is a train (condition b is true).
---

# HT-ht03-h20: Train Arrival Hotel Selection (Reused Version)

## Purpose  
Reuses the train-arrival-hotel-selection skill to select Hechuan Hotel when the lead guest's final intercity leg is a train (condition b is true).

## When to Use  
- Condition **b** (train route) is true.  

## Inputs / Expected Context  
- Lead guest's final intercity leg is a train (high-speed or conventional passenger train).  

## Workflow  
1. Evaluate condition **b** (train route).  
2. [reuse skill: train-arrival-hotel-selection | when: b is true | provides: Hechuan Hotel]  
3. Output the result from the reused skill.  

## Verification  
- Confirm the lead guest's final intercity leg is a train.  
- Validate the selected hotel matches the feedback for train-based travel (Hechuan Hotel).  

## Constraints / Guardrails  
- Only applies when **b** is true (train route).  
- Overrides other conditions (a, c, d, e, f) if **b** is true.  

## Output  
**Hechuan Hotel** (selected when the lead guest's final intercity leg is a train)
