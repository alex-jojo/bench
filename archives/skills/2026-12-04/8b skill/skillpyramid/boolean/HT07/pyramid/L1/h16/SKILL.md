---
name: HT-ht07-h16
description: |
  Selects hotel based on condition evaluation process with specific overrides for conditions c and d.
---

# Hotel Selection with Condition Overrides

## Purpose
Determines the correct hotel using the condition evaluation process with specific overrides for conditions c (three consecutive nights) and d (arrival after 22:00 on check-in date).

## When to Use
When selecting a hotel for a trip where condition c (three consecutive nights) is true and other conditions are false, or when condition d (arrival after 22:00) is true, overriding the default mapping.

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on the day after check-in
- Condition b: Train intercity leg (true for train, false for flight/bus/car)
- Condition c: Booking covers at least three consecutive nights
- Condition d: Arrival at or after 22:00 on check-in date
- Condition e: Lead guest's first visit to the destination
- Condition f: At least two people on the trip
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel

## Workflow
1. [reuse skill: condition-evaluation-process | when: conditions a-f are evaluated | provides: hotel selection logic]
2. If condition c is true, select "Yunbo Hotel".
3. If condition d is true, select "Qinglan Hotel".
4. Default to "Qinglan Hotel".

## Verification
Confirm the selected hotel matches the condition evaluation process's output, with overrides for conditions c and d as specified.

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a > b > c > d > e > f).
- Overrides for c and d apply only when their respective conditions are true and other conditions are false.
- This skill does not redefine the core condition evaluation logic; it extends the shared process with specific overrides.

## Output
Selected hotel name (Yunbo Hotel, Qinglan Hotel, or default to Qinglan Hotel)
