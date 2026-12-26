---
name: HT-ht05-h15
description: |
  Selects Songting Hotel for meetings starting before 09:00 on the morning after check-in, with priority to train arrival logic
---

# HT-HT05-H15: Meeting Timing Hotel Selection

## Purpose
Selects Songting Hotel for meetings starting before 09:00 on the morning after check-in, with priority to train arrival logic when applicable.

## When to Use
When a meeting starts strictly before 09:00 on the morning after check-in (condition a is true), and the lead guest's final intercity leg is not a train (condition b is false).

## Inputs / Expected Context
- Condition a: True (meeting before 09:00)
- Condition b: False (not a train arrival)
- Other conditions (c, d, e, f): May be true or false, but condition b takes precedence

## Workflow
1. Evaluate if condition b (train arrival) is true
   - [reuse skill: train-arrival-hechuan | when: condition b is true | provides: Hechuan Hotel]
2. If condition b is false, check if condition a (meeting before 09:00) is true
   - If true, select Songting Hotel
   - If false, use default (d) for hotel selection

## Verification
- Confirm the lead guest's final intercity leg is not a train (condition b is false)
- Verify the meeting time is before 09:00 on the morning after check-in (condition a is true)
- Ensure the selected hotel matches the criteria for the applicable condition

## Constraints / Guardrails
- Only applies when condition b is false and condition a is true
- Takes precedence over other conditions (c, d, e, f) when applicable
- Does not conflict with train arrival logic when condition b is true

## Output
Songting Hotel (when condition a is true and condition b is false)
