---
name: HT-ht04-h18
description: |
  **Skill:** Delegates hotel selection to condition-evaluation-hotel-selection when the lead guest's final intercity leg is a train.
---

# Condition Evaluation for Hotel Selection (Train Arrival)

## Purpose
Delegates hotel selection to the shared condition evaluation logic when the lead guest's final intercity leg is a train.

## When to Use
- When the lead guest's final intercity leg is a train (b = true)
- When evaluating hotel contracts based on priority conditions
- When determining hotel assignments for group travel

## Inputs / Expected Context
- Condition b: Final intercity leg is train (not flight/coach)
- Condition a: Meeting starts before 09:00 on day after check-in
- Condition c: Booking covers ≥3 consecutive nights
- Condition d: Arrival at or after 22:00 on check-in date
- Condition e: Lead guest's first visit to destination
- Condition f: At least two travelers on trip

## Workflow
[reuse skill: condition-evaluation-hotel-selection | when: b = true | provides: hotel selection based on first true condition (a-f)]
The skill delegates to the shared condition evaluation logic when the lead guest's final intercity leg is a train. The shared skill evaluates conditions a-f in order and applies the first true condition's rule, defaulting to the fourth option if all are false.

## Verification
- Confirm the shared skill evaluates conditions a-f in order
- Validate the hotel selection matches the first true condition's rule
- Verify the default is applied when all conditions are false

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a-f)
- Default applies only when all conditions are false
- Hotel selection must follow the specific rule for the first true condition
- No conditions can override the evaluation order

## Output
- Hotel contract based on first true condition (a-f)
- Default hotel if all conditions are false
