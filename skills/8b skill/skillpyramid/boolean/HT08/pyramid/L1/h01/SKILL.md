---
name: HT-ht08-h01
description: |
  Selects the appropriate hotel based on trip conditions when the lead guest arrives by train (condition b = true).
---

# Hotel Selection for Train Arrival

## Purpose
Determines the correct hotel for a trip where the lead guest arrives by train (condition b = true) using the standardized condition evaluation workflow.

## When to Use
- When the lead guest arrives by train (condition b = true)
- When the booking covers three consecutive nights (condition c = true)
- When the arrival time meets the 22:00 cutoff (condition d = true)

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Intercity transportation type (train)
- Booking duration (three consecutive nights)
- Arrival time relative to check-in date

## Workflow
1. [reuse skill: condition-evaluation-workflow | when: conditions a → b → c are evaluated | provides: first true condition's hotel selection]
2. Apply the hotel selection result from the condition-evaluation-workflow

## Verification
- Confirm the condition-evaluation-workflow is called
- Validate the hotel selection matches the first true condition's outcome

## Constraints / Guardrails
- Assumes condition-evaluation-workflow handles all condition logic
- Only applicable when train arrival (condition b = true) is explicitly met
- Does not handle hotel-specific mappings directly

## Output
- The hotel selected based on the first true condition from the evaluation process
