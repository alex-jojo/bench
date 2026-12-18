---
name: HT-ht10-h15
description: |
  Determines hotel selection when condition d (arrival at or after 22:00 on check-in date) is true, excluding "Hechuan Hotel" based on observed patterns
---

# Hotel Selection for Late Arrival (Condition d)

## Purpose
Identify the correct hotel when the arrival time meets condition d (22:00 or later on the check-in date), ensuring "Hechuan Hotel" is excluded based on observed patterns.

## When to Use
When evaluating hotel options for a trip where the arrival time meets condition d (22:00 or later on the check-in date), and the first true condition among a, b, or c has not been triggered.

## Inputs / Expected Context
- Condition d: Arrival at or after 22:00 on the check-in date
- Condition e: First visit to destination
- Condition f: At least two people on the trip
- Reuse of condition evaluation logic from condition-order-evaluation

## Workflow
1. [reuse skill: condition-order-evaluation | when: conditions a, b, or c are evaluated | provides: first true condition result]
2. If all conditions a, b, and c are false, apply d-specific logic:
   - Exclude "Hechuan Hotel" when d is true (arrival at 22:00 or later)
   - Prioritize hotels associated with d over other conditions
   - Use additional factors (e, f) to refine selection if needed

## Verification
Confirm that "Hechuan Hotel" is excluded when d is true and all prior conditions (a, b, c) are false. Validate that the selection aligns with observed patterns.

## Constraints / Guardrails
- Only applies when d is true and a, b, c are false
- Does not override condition-specific hotel mappings for a, b, or c
- Requires proper evaluation of a, b, and c via condition-order-evaluation first

## Output
Hotel selection excluding "Hechuan Hotel" for d-based scenarios, with fallback to other conditions or default logic
