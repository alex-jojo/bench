---
name: HT-ht05-h02
description: |
  Selects Qinglan Hotel when condition a is true, with priority to train arrival logic when applicable.
---

# HT-HT05-H02 - Meeting Timing Hotel Selection

## Purpose
Selects Qinglan Hotel when condition a is true, with priority to train arrival logic when applicable.

## When to Use
When the lead guest's meeting starts strictly before 09:00 on the morning after check-in (condition a is true), and condition b (train arrival) is not applicable.

## Inputs / Expected Context
- Condition a: True (meeting starts before 09:00 on day after check-in)
- Condition b: May be true or false, but takes precedence if applicable
- Other conditions (c, d, e, f) may be true or false

## Workflow
1. Evaluate if condition b (train arrival) is true
   - [reuse skill: train-arrival-hechuan | when: condition b is true | provides: Hechuan Hotel selection]
2. If condition b is true, use Hechuan Hotel from train-arrival-hechuan
3. If condition b is false, check if condition a is true
   - If true, select Qinglan Hotel
   - If false, delegate to other conditions or default

## Verification
- Confirm the lead guest's final intercity leg is not a train (condition b false)
- Verify the selected hotel matches Qinglan Hotel when condition a is true and condition b is false

## Constraints / Guardrails
- Only applies when condition b is false and condition a is true
- Takes precedence over other conditions (c, d, e, f) when applicable
- Does not conflict with train-arrival-hechuan when condition b is true

## Output
Qinglan Hotel (when condition a is true and condition b is false)
