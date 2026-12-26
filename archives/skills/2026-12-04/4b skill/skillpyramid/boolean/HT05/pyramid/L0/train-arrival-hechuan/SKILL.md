---
name: train-arrival-hechuan
description: |
  Selects Hechuan Hotel specifically for trips arriving by train, overriding other conditions when applicable.
---

# Train Arrival Hechuan Hotel

## Purpose
Selects Hechuan Hotel specifically for trips arriving by train, overriding other conditions when applicable.

## When to Use
When the lead guest's final intercity leg is a train (condition b is true), regardless of other factors.

## Inputs / Expected Context
- Condition b: True (train arrival)
- Other conditions (a, c, d, e, f) may be true or false, but condition b takes precedence

## Workflow
1. Evaluate if condition b (train arrival) is true
2. [reuse skill: train-arrival-hechuan | when: condition b is true | provides: Hechuan Hotel selection]
3. If true, select Hechuan Hotel as the contract hotel
4. If condition b is false, delegate to other conditions or default

## Verification
- Confirm the lead guest's final intercity leg is a train (train, high-speed train, conventional passenger train)
- Verify the selected hotel matches Hechuan Hotel in the itinerary

## Constraints / Guardrails
- Only applies when condition b is true
- Takes precedence over other conditions (a, c, d, e, f) when applicable
- Does not conflict with other conditions that may also be true

## Output
Hechuan Hotel (specifically for train arrivals)
