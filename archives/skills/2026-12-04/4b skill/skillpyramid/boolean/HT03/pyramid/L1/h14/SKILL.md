---
name: HT-ht03-h14
description: |
  Selects hotel based on lead guest's travel mode and arrival conditions.
---

# HT-ht03-h14 Hotel Selection

## Purpose  
Determines the contract hotel based on the lead guest's travel mode and arrival conditions.

## When to Use  
- Lead guest arrives by train (condition b is true).  
- Conditions a, c, d, e, f are evaluated in order, but condition b takes precedence.  

## Inputs / Expected Context  
- Lead guest's final intercity leg is a train (high-speed or conventional passenger train).  
- Arrival time and meeting time constraints as defined by conditions a, c, d, e, f.  

## Workflow  
1. Evaluate conditions a, b, c, d, e, f in order.  
2. If condition **b** (train route) is true:  
   [reuse skill: train-arrival-hotel-selection | when: b is true | provides: Hechuan Hotel]  
3. If no conditions are true, use the default hotel selection logic.  

## Verification  
- Confirm the lead guest's final intercity leg is a train.  
- Validate the selected hotel matches the feedback for train-based travel.  

## Constraints / Guardrails  
- Only applies when **b** is true (train route).  
- Overrides other conditions (a, c, d, e, f) if **b** is true.  

## Output  
**Hechuan Hotel** (selected when the lead guest's final intercity leg is a train)
