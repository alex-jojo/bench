---
name: HT-ht04-h11
description: |
  Selects hotel contract based on priority conditions using shared evaluation logic
---

# Hotel Selection Based on Priority Conditions

## Purpose
Selects hotel contract based on priority conditions using shared evaluation logic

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
[reuse skill: condition-evaluation-hotel-selection | when: conditions a-f are evaluated | provides: first true condition-based hotel selection]
1. Trigger condition evaluation process using shared logic
2. System applies priority rules in order (a-f)
3. Returns hotel contract based on first true condition
4. Defaults to fourth option if all conditions are false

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
