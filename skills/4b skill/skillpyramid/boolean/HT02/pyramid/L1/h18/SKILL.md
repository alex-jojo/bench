---
name: HT-ht02-h18
description: |
  Select the contract hotel based on the first true condition, with a reuse reference to the Songting Hotel selection when condition a is true.
---

# HT-ht02-h18: Hotel Selection with Condition A Check

## Purpose
Determine the contract hotel by evaluating conditions in sequence, with a reuse reference to the Songting Hotel selection when condition a (meeting before 09:00) is true.

## When to Use
- When the first true condition in the evaluation sequence is a (meeting before 09:00), reuse the Songting Hotel selection skill.
- When the first true condition is c (three consecutive nights), select Hechuan Hotel.
- Otherwise, evaluate other conditions or use the default.

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on the morning after check-in.
- Condition b: Train travel to destination (true for train, false for bus, flight, or car).
- Condition c: Booking covers at least three consecutive nights.
- Condition d: Arrival at or after 22:00 on check-in date.
- Condition e: Lead guest's first visit to destination.
- Condition f: At least two people on the trip.

## Workflow
1. Check if condition a is true. If yes, [reuse skill: select-songting-for-meeting-before-0900 | when: condition a is true | provides: Songting Hotel selection].
2. If a is false, check condition b. If true, select the hotel based on train travel rules.
3. If b is false, check condition c. If true, select Hechuan Hotel.
4. If c is false, check condition d. If true, select the hotel based on arrival time.
5. If d is false, check condition e. If true, select the hotel based on first visit.
6. If e is false, check condition f. If true, select the hotel based on group size.
7. If none of the conditions are true, use the default (Qinglan Hotel).

## Verification
- Confirm the meeting time is strictly before 09:00 on the day after check-in if condition a is true.
- Ensure the first true condition in the evaluation sequence is correctly identified and applied.
- Validate the hotel selection aligns with the first true condition's requirements.

## Constraints / Guardrails
- Only applies when condition a is the first true condition in the evaluation sequence.
- Does not override other conditions if they are true and evaluated first.
- Assumes the meeting time is strictly before 09:00 (not 09:00 or later) when condition a is true.
- Maintains the original logic for conditions b, c, d, e, f as per the original skill.

## Output
Hechuan Hotel (when condition c is true) or the hotel selected via the first true condition (including Songting Hotel via condition a).
