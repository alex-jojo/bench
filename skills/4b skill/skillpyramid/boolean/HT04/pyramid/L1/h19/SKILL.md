---
name: HT-ht04-h19
description: |
  **Skill:**
---

**Skill:**  
Determines the contract hotel by delegating to the shared condition-evaluation-hotel-selection skill for priority-based decision-making.

# Hotel Selection Based on Priority Conditions

## Purpose
Uses the shared condition-evaluation-hotel-selection skill to determine the appropriate hotel based on priority conditions (a-f) and default rules.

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
[reuse skill: condition-evaluation-hotel-selection | when: evaluating hotel selection conditions | provides: hotel contract based on first true condition (a-f) or default]

## Verification
- Confirm the shared skill correctly evaluates conditions in order (a-f)
- Validate the selected hotel matches the condition's specified rule
- Verify the default is applied when all conditions are false

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a-f)
- Default applies only when all conditions are false
- Hotel selection must follow the specific rule for the first true condition
- No conditions can override the evaluation order

## Output
- Hotel contract based on first true condition (a-f) or default
