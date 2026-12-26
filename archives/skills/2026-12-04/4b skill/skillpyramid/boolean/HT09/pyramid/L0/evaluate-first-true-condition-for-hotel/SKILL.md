---
name: evaluate-first-true-condition-for-hotel
description: |
  Evaluates conditions a-f in order to determine the first true condition, which dictates the hotel selection.
---

# Evaluate First True Condition for Hotel

## Purpose
Determines the hotel based on the first true condition among a, b, c, d, e, f.

## When to Use
- When evaluating hotel selection criteria
- When conditions a-f need to be checked in priority order
- When the first true condition determines the hotel

## Inputs / Expected Context
- Conditions a-f (boolean values)
- Hotel options (Songting, Yunbo, Hechuan, Qinglan)

## Workflow
1. Check condition a (meeting before 09:00 on check-in day +1)
2. If a is true, select corresponding hotel
3. If a is false, check condition b (train arrival)
4. If b is true, select corresponding hotel
5. If b is false, check condition c (≥3 nights)
6. If c is true, select corresponding hotel
7. If c is false, check condition d (arrival ≥22:00)
8. If d is true, select corresponding hotel
9. If d is false, check condition e (first visit)
10. If e is true, select corresponding hotel
11. If all conditions false, use default hotel

## Verification
- Confirm the first true condition is correctly identified
- Verify the corresponding hotel is selected for that condition
- Ensure the default is used when no conditions are true

## Constraints / Guardrails
- Conditions must be checked in the specified order
- Hotel selection must follow the condition's rule
- Default must be used when no conditions are true
- No conflicting conditions should exist

## Output
- Hotel selection based on the first true condition (a-f) or default
