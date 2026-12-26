---
name: HT-ht05-h19
description: |
  Selects Hechuan Hotel for first-time visits (e = true), but prioritizes train arrival (condition b) when applicable.
---

## Purpose
Selects Hechuan Hotel for first-time visits (e = true), but prioritizes train arrival (condition b) when applicable.

## When to Use
When the lead guest's first visit (e = true) and condition b (train arrival) is not true. If condition b is true, delegate to the train-arrival-hechuan skill.

## Inputs / Expected Context
- Condition e: True (first-time visit)
- Condition b: May be true or false, but takes precedence if true
- Other conditions (a, c, d, f) may also be relevant

## Workflow
1. Evaluate if condition b (train arrival) is true.
   - If true, [reuse skill: train-arrival-hechuan | when: condition b is true | provides: Hechuan Hotel]
   - If false, check if condition e (first-time visit) is true.
     - If true, select Hechuan Hotel.
     - If false, delegate to other conditions or default.

## Verification
- Confirm the lead guest's final intercity leg is a train (train, high-speed train, conventional passenger train) if condition b is true.
- Verify the selected hotel matches Hechuan Hotel in the itinerary for first-time visits (e = true).

## Constraints / Guardrails
- Only applies when condition b is false and condition e is true.
- Takes precedence over other conditions (a, c, d, f) when applicable.
- Does not conflict with other conditions that may also be true.

## Output
Hechuan Hotel (specifically for first-time visits when condition b is false)
