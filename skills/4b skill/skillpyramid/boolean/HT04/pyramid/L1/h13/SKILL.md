---
name: HT-ht04-h13
description: |
  **Skill:** Delegates condition evaluation logic to the shared hotel selection rule engine for business trip itineraries.
---

# Condition Evaluation for Hotel Selection

## Purpose
Delegates condition evaluation logic to the shared hotel selection rule engine for business trip itineraries.

## When to Use
- When selecting a hotel contract based on priority conditions
- When evaluating business trip itineraries
- When determining hotel assignments for group travel

## Inputs / Expected Context
- Condition a: Meeting starts before 09:00 on day after check-in
- Condition b: Final intercity leg is train (not flight/coach)
- Condition c: Booking covers ≥3 consecutive nights
- Condition d: Arrival at or after 22:00 on check-in date
- Condition e: Lead guest's first visit to destination
- Condition f: At least two travelers on trip

## Workflow
1. [reuse skill: condition-evaluation-hotel-selection | when: conditions a-f are evaluated | provides: first true condition or default]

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
