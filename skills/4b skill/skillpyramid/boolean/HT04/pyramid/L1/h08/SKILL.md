---
name: HT-ht04-h08-revised
description: |
  Selects hotel based on shared condition evaluation logic for business trip itineraries.
---

# HT-ht04-h08: Hotel Selection Based on Condition Evaluation

## Purpose
Selects the appropriate hotel contract using the shared condition evaluation logic for business trip itineraries.

## When to Use
- When determining hotel assignments based on priority conditions (a-f)
- When evaluating business trip itineraries for hotel selection
- When applying the shared condition evaluation logic to hotel selection

## Inputs / Expected Context
- Condition a: Meeting starts before 09:00 on day after check-in
- Condition b: Final intercity leg is train (not flight/coach)
- Condition c: Booking covers ≥3 consecutive nights
- Condition d: Arrival at or after 22:00 on check-in date
- Condition e: Lead guest's first visit to destination
- Condition f: At least two travelers on trip
- Shared condition evaluation logic (condition-evaluation-hotel-selection)

## Workflow
1. [reuse skill: condition-evaluation-hotel-selection | when: conditions a-f are evaluated | provides: first true condition result]
2. Apply the hotel contract determined by the shared condition evaluation logic.

## Verification
- Confirm the shared logic correctly evaluates conditions in order (a-f)
- Validate that the selected hotel matches the first true condition's rule
- Ensure the shared logic applies the first true condition's hotel selection

## Constraints / Guardrails
- The shared logic must evaluate conditions in strict order (a-f)
- The shared logic must follow the priority rules for condition evaluation
- No conditions can override the evaluation order

## Output
- Hotel contract based on the first true condition (a-f) from the shared evaluation
- Default hotel if all conditions are false
