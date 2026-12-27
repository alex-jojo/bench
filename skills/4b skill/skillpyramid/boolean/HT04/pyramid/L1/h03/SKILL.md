---
name: HT-ht04-h03
description: |
  **Skill:** Delegates hotel selection to a shared condition-evaluation process when the lead guest's final intercity leg is a train.
---

# HT-ht04-h03: Train Arrival Hotel Selection

## Purpose
Delegates hotel selection to a shared condition-evaluation process when the lead guest's final intercity leg is a train.

## When to Use
- When the lead guest's final intercity leg is a train (b = true)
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
1. [reuse skill: condition-evaluation-hotel-selection | when: b = true | provides: hotel selection based on condition a-f]
2. The shared skill evaluates conditions a-f in sequence and applies the first true condition's hotel rule.
3. If all conditions are false, the default hotel is applied.

## Verification
- Confirm the shared skill correctly evaluates conditions a-f in order
- Validate the selected hotel matches the first true condition's rule
- Verify the default is applied when all conditions are false

## Constraints / Guardrails
- The shared skill must evaluate conditions in strict order (a-f)
- Default applies only when all conditions are false
- Hotel selection must follow the specific rule for the first true condition
- No conditions can override the evaluation order

## Output
- Hotel contract based on first true condition (a-f)
- Default hotel if all conditions are false
