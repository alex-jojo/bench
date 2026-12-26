---
name: HT-ht05-h01
description: |
  Determines contract hotel based on arrival method and timing, with priority to train arrivals.
---

# HT-HT05-H01 Hotel Selection

## Purpose
Selects the appropriate hotel based on arrival method and timing, prioritizing train arrivals.

## When to Use
When evaluating hotel selection for a business trip, specifically when the lead guest's final intercity leg is a train (condition b) or when arrival timing meets specific criteria.

## Inputs / Expected Context
- Condition a: Meeting start time (08:59 or earlier is true)
- Condition b: Final intercity leg (train = true, flight = false)
- Condition c: Three consecutive nights (c = true)
- Condition d: Arrival after 22:00 on check-in date (d = true)
- Condition e: First visit to destination (e = true)
- Condition f: At least two people on trip (f = true)

## Workflow
1. [reuse skill: train-arrival-hechuan | when: condition b is true | provides: Hechuan Hotel selection]
2. If condition b is false, evaluate condition d (arrival after 22:00). If true, select hotel based on timing criteria.
3. If condition d is false, check condition c (three consecutive nights). If true, select hotel based on night count.
4. If none of the above conditions apply, use default hotel selection criteria.

## Verification
- Confirm the lead guest's final intercity leg method (train/flight)
- Verify arrival timing against 22:00 cutoff
- Check for three consecutive nights in the itinerary
- Ensure hotel selection aligns with priority conditions

## Constraints / Guardrails
- Only applies when condition b is true (train arrival)
- Takes precedence over other conditions when applicable
- Does not conflict with other conditions that may also be true
- Default selection follows standard hotel booking rules when no specific condition applies

## Output
Hechuan Hotel (for train arrivals) or hotel based on timing/night count criteria
