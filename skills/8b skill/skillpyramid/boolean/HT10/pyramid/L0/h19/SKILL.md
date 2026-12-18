---
name: HT-ht10-h19
description: |
  Selects the correct hotel based on trip conditions using shared evaluation logic and default criteria
---

## Purpose
Selects the correct hotel based on trip conditions using shared evaluation logic and default criteria when all primary conditions are false.

## When to Use
When selecting a hotel for a trip where all conditions a, b, and c are false, and the default is determined by d, e, and f.

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on the day after check-in
- Condition b: Train intercity leg (true for trains, false for coach/flight/car)
- Condition c: At least three consecutive nights
- Condition d: Arrival at or after 22:00 on check-in date
- Condition e: First visit to destination
- Condition f: At least two people on the trip

## Workflow
1. [reuse skill: condition-order-evaluation | when: conditions a, b, c are evaluated | provides: hotel selection based on first true condition]
2. If a hotel is selected from a, b, or c, use that hotel.
3. Else, determine the default hotel based on d, e, and f:
   - If d (arrival after 22:00) and e (first visit) are true, select Yunbo Hotel.
   - If d and f are true, select Hechuan Hotel.
   - If e and f are true, select Qinglan Hotel.
   - If none of the above, select the default hotel (e.g., based on other criteria).

## Verification
Confirm that the hotel is selected based on the first true condition (a, b, c) or the default criteria (d, e, f).

## Constraints / Guardrails
- Conditions must be evaluated in order: a > b > c.
- Default selection must consider d, e, and f.
- Avoid Qinglan Hotel when e or d are true unless explicitly overridden.

## Output
The hotel selected based on the first true condition (a, b, or c) or the default when all are false.
