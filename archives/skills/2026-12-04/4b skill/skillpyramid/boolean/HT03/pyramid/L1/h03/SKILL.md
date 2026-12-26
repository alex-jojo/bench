---
name: HT-ht03-h03
description: |
  Selects the appropriate hotel based on the lead guest's arrival method and conditions, with a reuse reference for train-based travel scenarios.
---

# HT-ht03-h03: Car Arrival Hotel Selection

## Purpose  
Selects the appropriate hotel based on the lead guest's arrival method and conditions, with a reuse reference for train-based travel scenarios.

## When to Use  
- The lead guest arrives by car (intercity leg).  
- Conditions a, c, d, e, f are evaluated in order.  
- If condition b (train) is true, reuse the train-arrival-hotel-selection skill.  

## Inputs / Expected Context  
- Lead guest's final intercity leg is a car.  
- Conditions a, c, d, e, f as defined in the task.  

## Workflow  
1. Evaluate condition **b** (train route).  
   - If **b** is true: [reuse skill: train-arrival-hotel-selection | when: train route | provides: Hechuan Hotel].  
   - If **b** is false: Proceed to evaluate conditions a, c, d, e, f in order.  
2. Check condition **a** (meeting before 09:00).  
3. Check condition **c** (three consecutive nights).  
4. Check condition **d** (arrival after 22:00).  
5. Check condition **e** (first visit).  
6. Check condition **f** (at least two people).  
7. If none of the conditions are true, use the default (Hechuan Hotel).  

## Verification  
- Confirm the lead guest's intercity leg method (car vs. train).  
- Validate the selected hotel matches the feedback for the scenario.  

## Constraints / Guardrails  
- Only applies when **b** is false (car intercity leg).  
- Overrides other conditions (a, c, d, e, f) if **b** is true.  
- Default is Hechuan Hotel when no conditions apply.  

## Output  
**Hechuan Hotel** (selected based on the lead guest's arrival method and conditions).
