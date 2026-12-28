---
name: HT-ht03-h11
description: |
  Selects Yunbo Hotel when condition d (arrival at or after 22:00) is true, with a reuse reference to train-arrival-songting-selection for condition b (train arrival) priority.
---

# HT-ht03-h11: Hotel Selection Based on Arrival Time

## Purpose
Determines the hotel based on the lead guest's arrival time (condition d) when it is the first true condition, with condition b (train arrival) checked first via a reuse reference to train-arrival-songting-selection.

## When to Use
- When the hotel arrival time is at or after 22:00 on the check-in date (condition d is true).
- When condition b (train arrival) is true and takes precedence over other conditions.

## Inputs / Expected Context
- Condition d (arrival at or after 22:00) is true.
- Condition b (train arrival) may also be true, but is checked first via the reuse reference.

## Workflow
1. [reuse skill: train-arrival-songting-selection | when: condition b is true | provides: hotel selection based on first true condition]
2. If condition b is false, check if condition d is true.
3. If condition d is true, select Yunbo Hotel.

## Verification
- Confirm that condition d is true and is the first valid condition after checking condition b.
- Ensure the selected hotel aligns with the first true condition.

## Constraints / Guardrails
- Only applies when condition d is true and is the first valid condition after checking condition b.
- Does not override other conditions if they are also true but not evaluated first.

## Output
- Yunbo Hotel (selected when condition d is true and condition b is false).
