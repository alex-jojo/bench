---
name: HT-ht05-h05
description: |
  Selects Hechuan Hotel specifically for trips arriving by train (condition b is true) by delegating to the train-arrival-hechuan skill.
---

# HT-HT05-H05: Train Arrival Hotel Selection

## Purpose
Selects Hechuan Hotel specifically for trips arriving by train (condition b is true) by delegating to the train-arrival-hechuan skill.

## When to Use
When the lead guest's final intercity leg is a train (condition b is true), regardless of other factors.

## Inputs / Expected Context
- Condition b: True (train arrival)
- Other conditions (a, c, d, e, f) may be true or false, but condition b takes precedence

## Workflow
1. Evaluate if condition b (train arrival) is true
2. [reuse skill: train-arrival-hechuan | when: condition b is true | provides: selects Hechuan Hotel for train arrivals]
3. If condition b is false, delegate to other conditions or default

## Verification
- Confirm the lead guest's final intercity leg is a train (train, high-speed train, conventional passenger train)
- Verify the selected hotel matches Hechuan Hotel in the itinerary

## Constraints / Guardrails
- Only applies when condition b is true
- Delegates to train-arrival-hechuan skill for implementation details
- Takes precedence over other conditions (a, c, d, e, f) when applicable
- Does not conflict with other conditions that may also be true

## Output
Hechuan Hotel (specifically for train arrivals)
