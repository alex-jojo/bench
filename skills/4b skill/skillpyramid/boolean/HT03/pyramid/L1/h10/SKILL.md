---
name: HT-ht03-h10
description: |
  Selects the Songting Hotel when the lead guest arrives by train (condition b) and the arrival is after 22:00 on the check-in date (condition d).
---

# HT-ht03-h10: Train Arrival Hotel Selection

## Purpose
Selects the Songting Hotel when the lead guest arrives by train (condition b) and the arrival is after 22:00 on the check-in date (condition d).

## When to Use
- When the lead guest's final intercity leg is a train (condition b is true).
- When condition b is true and condition d is also true.

## Inputs / Expected Context
- Condition b (train arrival) is true.
- Condition d (arrival at or after 22:00) is true.
- Other conditions (a, c, e, f) are false or irrelevant.

## Workflow
1. Check if condition b (train arrival) is true.
2. [reuse skill: train-arrival-songting-selection | when: condition b is true | provides: hotel selection based on first true condition]
3. If condition d (arrival after 22:00) is also true, confirm Songting Hotel is selected.

## Verification
- Confirm condition b is true and is the first true condition.
- Ensure the selected hotel aligns with the first true condition (condition b).

## Constraints / Guardrails
- Only applies when condition b is true and condition d is also true.
- Does not override other conditions if they are also true but not evaluated first.

## Output
- The Songting Hotel is selected when the lead guest arrives by train and the arrival is after 22:00 on the check-in date.
