---
name: HT-ht05-h06
description: |
  Determines hotel based on meeting time (condition a) and train arrival (condition b), with train arrivals prioritized.
---

# HT-ht05-h06 Hotel Selection

## Purpose
Selects hotel based on meeting time (condition a) and train arrival (condition b), with train arrivals prioritized.

## When to Use
When evaluating hotel selection for a trip with two travelers, first-time visit, high-speed train arrival, and one-night stay with 23:00 check-in.

## Inputs / Expected Context
- Condition a: True (meeting before 09:00 on day after check-in)
- Condition b: True (train arrival)
- Condition d: True (arrival after 22:00)
- Other conditions (c, e, f) may be true or false

## Workflow
1. Check if condition a (meeting before 09:00) is true
2. [reuse skill: train-arrival-hechuan | when: condition b is true | provides: Hechuan Hotel selection]
3. If condition b is false, evaluate remaining conditions (c, d, e, f) in order
4. If no conditions apply, use default hotel selection

## Verification
- Confirm the lead guest's final intercity leg is a train (condition b)
- Verify the selected hotel matches Hechuan Hotel when condition b is true
- Check that condition a is evaluated first but overridden by condition b when applicable

## Constraints / Guardrails
- Prioritizes train arrivals (condition b) over meeting time (condition a)
- Only applies when condition b is true
- Does not conflict with other conditions that may also be true
- Takes precedence over other conditions when applicable

## Output
Hechuan Hotel (when condition b is true) or Yunbo Hotel (when condition a is true and condition b is false)
