---
name: HT-ht05-h09
description: |
  Selects hotel based on priority conditions, with explicit reuse of train-arrival logic when applicable.
---

# HT-ht05-h09 Rewritten

## Purpose
Selects hotel based on priority conditions, with explicit reuse of train-arrival logic when applicable.

## When to Use
When evaluating hotel selection for a business trip, prioritizing train arrivals (condition b) over other conditions.

## Inputs / Expected Context
- Condition b: True (train arrival) or False (non-train arrival)
- Other conditions (a, c, d, e, f) may be true or false

## Workflow
1. [reuse skill: train-arrival-hechuan | when: condition b is true | provides: Hechuan Hotel]
2. If condition b is false, evaluate condition a (meeting starts before 09:00 on the morning after check-in)
3. If condition a is true, select hotel based on first visit status (e) and arrival time (d)
4. If condition a is false, evaluate condition c (at least three consecutive nights)
5. If condition c is true, select hotel based on arrival time (d)
6. If condition d is true (arrival at or after 22:00), select hotel based on first visit status (e)
7. If all conditions are false, use default hotel selection logic

## Verification
- Confirm the lead guest's final intercity leg type (train, bus, flight, car)
- Validate condition b status before applying train-arrival logic
- Verify hotel selection aligns with priority conditions and business trip requirements

## Constraints / Guardrails
- Train-arrival logic only applies when condition b is true
- Condition priority follows: b > a > c > d > e > f
- Default selection remains unchanged when all conditions are false
- Does not conflict with other conditions that may also be true

## Output
Hotel selection based on priority conditions, with Hechuan Hotel prioritized for train arrivals
