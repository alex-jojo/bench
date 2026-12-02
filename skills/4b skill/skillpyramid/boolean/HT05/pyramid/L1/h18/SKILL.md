---
name: HT-ht05-h18
description: |
  Selects Hechuan Hotel based on meeting start time (condition a) or train arrival (condition b), with priority to train arrival logic.
---

# HT-ht05-h18: Hotel Selection for Meeting Start Time or Train Arrival

## Purpose
Selects Hechuan Hotel when a meeting starts before 09:00 (condition a) or when the lead guest arrives by train (condition b), with train arrival taking precedence.

## When to Use
When the lead guest's final intercity leg is a train (condition b is true) or a meeting starts before 09:00 (condition a is true), and other conditions are not met.

## Inputs / Expected Context
- Condition a: True if meeting starts before 09:00
- Condition b: True if arrival is by train
- Condition c: True if 3+ nights
- Condition d: True if arrival at or after 22:00
- Condition e: True if first visit
- Condition f: True if at least two travelers

## Workflow
1. [reuse skill: train-arrival-hechuan | when: condition b is true | provides: Hechuan Hotel for train arrivals]
2. If condition b is false, evaluate condition a:
   a. If condition a is true, select Hechuan Hotel
   b. If condition a is false, delegate to default logic

## Verification
- Confirm the lead guest's final intercity leg (train or not)
- Verify meeting start time (before 09:00 or not)
- Ensure 3+ nights (condition c) or arrival timing (condition d)
- Check if it's the first visit (condition e) and group size (condition f)

## Constraints / Guardrails
- Only applies when condition b is true or condition a is true
- Takes precedence over other conditions when applicable
- Does not conflict with condition c, d, e, or f when they are also true
- Must check condition b first before evaluating condition a

## Output
Hechuan Hotel (specifically for train arrivals or meetings starting before 09:00)
