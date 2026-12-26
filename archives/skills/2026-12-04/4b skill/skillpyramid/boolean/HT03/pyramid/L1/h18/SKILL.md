---
name: HT-ht03-h18
description: |
  **Skill:** Selects default hotel when all six conditions are false, with a check for condition b (train) to prioritize train-arrival hotel selection.
---

# HT-ht03-h18 Default Hotel Selection

## Purpose  
Selects the default hotel when all six conditions are false, with a check for condition b (train) to prioritize the train-arrival hotel selection.

## When to Use  
- All six conditions (a, b, c, d, e, f) are false.  
- Specifically, when condition b (train) is true, delegate to the train-arrival-hotel-selection skill.

## Inputs / Expected Context  
- Lead guest's final intercity leg (condition b).  
- All six conditions (a, b, c, d, e, f) are false.  

## Workflow  
1. Evaluate condition **b** (train route).  
2. If **b** is true, [reuse skill: train-arrival-hotel-selection | when: condition b is true | provides: selects Hechuan Hotel].  
3. If **b** is false, proceed with the default hotel selection based on prior visits and travel mode.  

## Verification  
- Confirm condition **b** (train) is true or false.  
- Validate the selected hotel matches the feedback for train-based travel (Hechuan Hotel) or the default logic when b is false.  

## Constraints / Guardrails  
- Only applies when all six conditions are false.  
- Overrides default logic if condition **b** is true (train route).  

## Output  
- **Hechuan Hotel** if condition **b** is true (via train-arrival-hotel-selection).  
- Default hotel selection (Songting, Yunbo, or Qinglan) if condition **b** is false.
