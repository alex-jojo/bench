---
name: HT-ht05-h07
description: |
  Selects the contract hotel based on arrival conditions, delegating train arrivals to a specialized skill.
---

# HT-ht05-h07 (Rewritten)

## Purpose
Selects the contract hotel based on arrival conditions, delegating train arrivals to a specialized skill.

## When to Use
When the lead guest's final intercity leg is a train (condition b is true) and meets check-in timing requirements (condition d is true).

## Inputs / Expected Context
- Condition b: True (train arrival)
- Condition d: True (arrival after 22:00)
- Other conditions (a, c, e, f) may be true or false

## Workflow
1. Evaluate if condition b (train arrival) is true
2. [reuse skill: train-arrival-hechuan | when: condition b is true | provides: Hechuan Hotel selection]
3. If condition b is false, delegate to other conditions or default

## Verification
- Confirm the lead guest's final intercity leg is a train (train, high-speed train, conventional passenger train)
- Verify the selected hotel matches Hechuan Hotel in the itinerary

## Constraints / Guardrails
- Only applies when condition b is true
- Takes precedence over other conditions (a, c, d, e, f) when applicable
- Does not conflict with other conditions that may also be true

## Output
Hechuan Hotel (specifically for train arrivals)
