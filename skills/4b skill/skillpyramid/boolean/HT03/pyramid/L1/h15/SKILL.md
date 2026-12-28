---
name: HT-ht03-h15
description: |
  Determines the hotel based on the first true condition among a, b, c, or d, with reuse of the train-arrival-songting-selection skill for condition b.
---

# HT-ht03-h15: Hotel Selection via Condition Priority

## Purpose
Selects the hotel based on the first true condition (a, b, c, or d) among the evaluated criteria, delegating to a specialized skill for train arrivals.

## When to Use
- When the first true condition among a, b, c, or d is evaluated.
- Specifically, when condition b (train arrival) is true and takes precedence.

## Inputs / Expected Context
- Condition a (meeting before 09:00), b (train arrival), c (three consecutive nights), d (arrival by 22:00).
- Other factors like e (first visit) and f (group size) are considered but not directly mapped to hotels.

## Workflow
1. Check if condition a (meeting before 09:00) is true.  
2. [reuse skill: train-arrival-songting-selection | when: condition b is true | provides: hotel selection based on condition b]  
3. If condition b (train arrival) is true and is the first true condition, delegate to the train-arrival-songting-selection skill.  
4. If other conditions (c, d, e, f) are also true, evaluate them in order but condition b takes precedence.  

## Verification
- Confirm that condition b is true and is the first true condition.  
- Ensure the train-arrival-songting-selection skill is invoked when condition b is prioritized.  
- Validate that the selected hotel aligns with the first true condition’s logic.

## Constraints / Guardrails
- Only applies when condition b is true and is the first true condition.  
- Does not override other conditions if they are also true but not evaluated first.  
- Assumes the train-arrival-songting-selection skill correctly maps condition b to the required hotel (Songting Hotel).  

## Output
- The hotel is selected based on the first true condition (a, b, c, or d), with condition b delegating to the train-arrival-songting-selection skill for train arrivals.
