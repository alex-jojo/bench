---
name: HT-ht04-h16
description: |
  Selects Songting Hotel when condition a is true by delegating to shared condition evaluation logic.
---

# HT-ht04-h16: Hotel Selection for Meeting Time Condition

## Purpose
Selects Songting Hotel when the lead guest's meeting starts strictly before 09:00 on the day after check-in by delegating to shared condition evaluation logic.

## When to Use
- When condition a (meeting before 09:00) is true
- When evaluating business trip itineraries with priority conditions
- When determining hotel assignments based on specific meeting time constraints

## Inputs / Expected Context
- Condition a: Meeting starts before 09:00 on day after check-in
- Condition b: Final intercity leg is train (not flight/coach)
- Condition c: Booking covers ≥3 consecutive nights
- Condition d: Arrival at or after 22:00 on check-in date
- Condition e: Lead guest's first visit to destination
- Condition f: At least two travelers on trip

## Workflow
[reuse skill: condition-evaluation-hotel-selection | when: a = true | provides: hotel selection based on first true condition]

## Verification
- Confirm the first true condition in the sequence
- Validate that the selected hotel matches the condition's specified rule
- Verify that the default is applied when all conditions are false

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a-f)
- Default applies only when all conditions are false
- Hotel selection must follow the specific rule for the first true condition
- No conditions can override the evaluation order

## Output
- Hotel contract based on first true condition (a-f)
- Default hotel if all conditions are false
