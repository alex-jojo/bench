---
name: HT-ht04-h06
description: |
  **Skill:**
---

**Skill:**  
Uses condition evaluation logic to determine hotel contract based on priority conditions (a-f). Delegates to the shared condition evaluation skill for hotel selection.

# Condition Evaluation for Hotel Selection

## Purpose
Uses shared condition evaluation logic to determine hotel contract based on priority conditions (a-f). Applies Hechuan Hotel when condition a is true.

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
1. [reuse skill: condition-evaluation-hotel-selection | when: evaluating hotel contract | provides: condition-based hotel selection]

## Verification
- Confirm the shared evaluation process correctly identifies condition a as true
- Validate that Hechuan Hotel is selected when condition a is true
- Verify that the default is applied when all conditions are false

## Constraints / Guardrails
- Shared evaluation process must follow strict condition order (a-f)
- Default applies only when all conditions are false
- Hotel selection must follow the specific rule for the first true condition
- No conditions can override the evaluation order

## Output
- Hotel contract based on first true condition (a-f)
- Default hotel if all conditions are false
