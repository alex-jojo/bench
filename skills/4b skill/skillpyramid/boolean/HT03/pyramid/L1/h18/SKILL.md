---
name: HT-ht03-h18
description: |
  Selects the hotel based on the lead guest's train arrival (condition b) or default rules when no conditions apply.
---

# HT-ht03-h18: Hotel Selection with Train Arrival Check

## Purpose
Selects the hotel based on the lead guest's train arrival (condition b) or default rules when no conditions apply.

## When to Use
- When the lead guest's final intercity leg is a train (condition b is true).
- When condition b is the first true condition among a, b, c, or d.
- When all conditions are false and the default applies.

## Inputs / Expected Context
- Condition b (train arrival) is true or false.
- Other conditions (a, c, d, e, f) are evaluated in order.
- The default hotel is "Songting Hotel".

## Workflow
1. Check if condition b (train arrival) is true.  
   [reuse skill: train-arrival-songting-selection | when: condition b is true | provides: hotel selection based on first true condition]
2. If condition b is true, use the result from the reused skill.  
3. If condition b is false, evaluate other conditions (a, c, d, e, f) in order.  
4. If any condition is true, use the corresponding hotel.  
5. If all conditions are false, apply the default ("Songting Hotel").

## Verification
- Confirm that condition b is true and the reused skill returns the correct hotel.  
- Ensure the default is used when no conditions apply.  
- Validate that the workflow respects the priority of conditions (b first, then a, c, d, e, f).

## Constraints / Guardrails
- Only applies when condition b is true and is the first true condition.  
- Does not override other conditions if they are also true but not evaluated first.  
- Default hotel remains "Songting Hotel" when no conditions are met.

## Output
- The hotel is selected based on the first true condition (Songting Hotel for train arrival) or the default ("Songting Hotel") when no conditions apply.
