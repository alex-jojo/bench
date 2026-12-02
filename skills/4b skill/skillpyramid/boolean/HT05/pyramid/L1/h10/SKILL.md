---
name: HT-ht05-h10
description: |
  Selects Hechuan Hotel for train arrivals (condition b) or uses three-night stay logic (condition c) when train arrival is not applicable.
---

# HT-HT05-H10: Train Arrival Priority Hotel Selector

## Purpose
Selects Hechuan Hotel for train arrivals (condition b) or uses three-night stay logic (condition c) when train arrival is not applicable.

## When to Use
When the lead guest's final intercity leg is a train (condition b is true) or when the stay is for three consecutive nights (condition c is true).

## Inputs / Expected Context
- Condition b: True (train arrival) or False (non-train arrival)
- Condition c: True (three consecutive nights) or False
- Other conditions (a, d, e, f) may be true or false

## Workflow
1. Check if condition b (train arrival) is true. If true, [reuse skill: train-arrival-hechuan | when: train arrival | provides: Hechuan Hotel selection]
2. If condition b is false, evaluate other conditions in order: a, c, d, e, f
3. Use the first true condition's mapping, or default if all are false

## Verification
- Confirm the lead guest's final intercity leg is a train (train, high-speed train, conventional passenger train) or check for three consecutive nights (condition c)
- Validate the selected hotel matches the determined condition's priority

## Constraints / Guardrails
- Only applies when condition b is true (train arrival)
- Takes precedence over other conditions when applicable
- Does not conflict with other conditions that may also be true

## Output
Hechuan Hotel (for train arrivals) or label determined by first true condition (a, c, d, e, f)
