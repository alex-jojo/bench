---
name: HT-ht05-h11
description: |
  Selects Hechuan Hotel when condition a (early meeting) is true or condition b (train arrival) is true, prioritizing train arrivals.
---

# HT-HT05-H11 - Hotel Selection Based on Conditions

## Purpose
Selects Hechuan Hotel when condition a (early meeting) is true or condition b (train arrival) is true, prioritizing train arrivals.

## When to Use
When the lead guest's final intercity leg is a train (condition b) or a meeting starts before 09:00 on the morning after check-in (condition a).

## Inputs / Expected Context
- Condition a: True if meeting starts strictly before 09:00 on the morning after check-in
- Condition b: True if final intercity leg is a train (condition b is true)
- Other conditions (c, d, e, f) may be true or false

## Workflow
1. [reuse skill: train-arrival-hechuan | when: condition b is true | provides: Hechuan Hotel]
2. If condition b is false, evaluate condition a
   If condition a is true, select Hechuan Hotel
   Else, proceed to other conditions (c, d, e, f) or default

## Verification
- Confirm the lead guest's final intercity leg is a train (train, high-speed train, conventional passenger train) for condition b
- Verify the meeting time meets condition a criteria (before 09:00 on the morning after check-in)
- Ensure the selected hotel matches Hechuan Hotel in the itinerary

## Constraints / Guardrails
- Prioritizes condition b (train arrival) over condition a
- Only applies when condition b is true or condition a is true
- Does not conflict with other conditions that may also be true
- Takes precedence over other conditions (c, d, e, f) when applicable

## Output
Hechuan Hotel (specifically for train arrivals or early meetings)
