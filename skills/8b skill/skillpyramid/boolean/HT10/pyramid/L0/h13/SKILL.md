---
name: HT-ht10-h13
description: |
  Selects hotel with priority to overrides for d = true and e = true after standard condition evaluation
---

# Hotel Selection with Condition Overrides

## Purpose
Selects the appropriate hotel by first applying standardized condition evaluation logic, then applying specific overrides for first-time visitors arriving after 22:00 on check-in date.

## When to Use
When selecting a hotel for a trip where the lead guest arrives after 22:00 on the check-in date (d = true) and is visiting the city for the first time (e = true), with conditions a, b, c, f being false.

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on the day after check-in
- Condition b: Train intercity leg (true for trains, false for coach/flight/car)
- Condition c: At least three consecutive nights
- Condition d: Arrival at or after 22:00 on check-in date
- Condition e: First visit to destination
- Condition f: At least two people on the trip

## Workflow
1. [reuse skill: condition-order-evaluation | when: evaluating a, b, c conditions | provides: first true condition result]
2. If all a, b, c are false:
   - Check if d = true (arrival ≥ 22:00) AND e = true (first visit)
   - If both are true, select "Hechuan Hotel" as override
   - Else use default hotel selection from condition-order-evaluation

## Verification
Confirm that condition-order-evaluation logic is applied first, then validate the override logic for d = true and e = true cases.

## Constraints / Guardrails
- Only applies overrides when d = true AND e = true
- Must ensure condition-order-evaluation is executed before any overrides
- Does not override condition-specific hotel mappings from other skills

## Output
The hotel selected based on condition evaluation logic or the "Hechuan Hotel" override for d = true and e = true cases
