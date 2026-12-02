---
name: HT-ht07-h01
description: |
  Selects the default hotel option "Qinglan Hotel" when all conditions (a, b, c, d, e, f) are false, leveraging the standardized condition evaluation process.
---

# HT-ht07-h01: Default Hotel Selection

## Purpose
Selects "Qinglan Hotel" as the default option when all conditions for hotel selection are false, leveraging the standardized condition evaluation process.

## When to Use
When all conditions (a, b, c, d, e, f) are false, indicating no specific hotel selection criteria apply.

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on the day after check-in
- Condition b: Train intercity leg (true for train, false for flight/bus/car)
- Condition c: Booking covers at least three consecutive nights
- Condition d: Arrival at or after 22:00 on check-in date
- Condition e: Lead guest's first visit to the destination
- Condition f: At least two people on the trip
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel

## Workflow
1. [reuse skill: condition-evaluation-process | when: all conditions are false | provides: standardized condition evaluation]
2. If the evaluation returns "Qinglan Hotel" as the default, confirm the selection.

## Verification
Confirm the selected hotel is "Qinglan Hotel" when all conditions are false, as per the standardized process.

## Constraints / Guardrails
- Only applicable when all conditions are false.
- Relies on the condition-evaluation-process for accurate condition prioritization and default handling.

## Output
"Qinglan Hotel"
