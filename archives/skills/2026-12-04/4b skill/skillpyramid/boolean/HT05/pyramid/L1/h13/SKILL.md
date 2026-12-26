---
name: HT-ht05-h13
description: |
  Selects Hechuan Hotel for train arrivals by delegating to the train-arrival-hechuan skill, aligning with shared logic for train-arrival scenarios.
---

# HT-HT05-H13: Train Arrival Hotel Selection

## Purpose
Selects Hechuan Hotel for train arrivals by delegating to the train-arrival-hechuan skill, aligning with shared logic for train-arrival scenarios.

## When to Use
When the lead guest's final intercity leg is a train (condition b is true), and the hotel selection is governed by train arrival rules.

## Inputs / Expected Context
- Condition b: True (train arrival)
- Other conditions (a, c, d, e, f) may be true or false, but condition b takes precedence

## Workflow
1. Evaluate if condition b (train arrival) is true
2. If true, [reuse skill: train-arrival-hechuan | when: condition b is true | provides: Hechuan Hotel]
3. If condition b is false, delegate to other conditions or default

## Verification
- Confirm the lead guest's final intercity leg is a train (train, high-speed train, conventional passenger train)
- Verify the selected hotel matches Hechuan Hotel via the reused skill

## Constraints / Guardrails
- Only applies when condition b is true
- Delegates to train-arrival-hechuan skill for consistent hotel selection
- Does not conflict with other conditions that may also be true

## Output
Hechuan Hotel (via reuse of train-arrival-hechuan skill) when condition b is true
