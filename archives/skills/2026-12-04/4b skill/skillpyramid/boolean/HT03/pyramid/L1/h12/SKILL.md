---
name: HT-ht03-h12
description: |
  Selects Qinglan Hotel when the booking covers three consecutive nights (condition c) and other conditions are false. Includes reuse reference for train-based hotel selection.
---

# HT-ht03-h12: Hotel Selection for Consecutive Nights

## Purpose
Selects Qinglan Hotel when the booking covers three consecutive nights (condition c) and other conditions are false. Includes reuse reference for train-based hotel selection.

## When to Use
- Condition **c** (3 consecutive nights) is true.
- Condition **b** (train arrival) is false.

## Inputs / Expected Context
- Booking covers at least three consecutive nights (c = true).
- Lead guest's final intercity leg is not a train (b = false).

## Workflow
1. Evaluate condition **b** (train arrival).  
   [reuse skill: train-arrival-hotel-selection | when: b is true | provides: Hechuan Hotel]  
   If **b** is true, delegate to `train-arrival-hotel-selection` (Hechuan Hotel).  
2. If **b** is false, evaluate condition **a** (meeting before 09:00).  
   If **a** is true, use the corresponding hotel (not specified in this case).  
3. If **a** is false, evaluate condition **c** (3 consecutive nights).  
   If **c** is true, select **Qinglan Hotel**.  
4. If **c** is false, use the default (Yunbo Hotel).

## Verification
- Confirm the booking covers three consecutive nights (c = true).  
- Validate the lead guest's final intercity leg is not a train (b = false).  
- Ensure the selected hotel matches the feedback for the given instance.

## Constraints / Guardrails
- Only applies when **b** is false (train arrival is not the final leg).  
- Overrides other conditions (a, c, d, e, f) if **b** is false.  
- Default to Yunbo Hotel if no conditions are met.

## Output
**Qinglan Hotel** (selected when the booking covers three consecutive nights and condition b is false).
