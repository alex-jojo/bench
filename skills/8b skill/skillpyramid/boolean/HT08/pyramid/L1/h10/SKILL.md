---
name: HT-ht08-h10
description: |
  Selects Hechuan Hotel when condition c (three consecutive nights) is the first true condition via the standardized condition-evaluation-workflow.
---

# Hotel Selection for Three-Night Stays

## Purpose
Chooses **Hechuan Hotel** when a booking covers at least three consecutive nights, using the condition-evaluation-workflow to prioritize conditions.

## When to Use
- When evaluating hotel options for stays of three or more nights
- When condition `c` is explicitly true
- When other conditions (`a`, `b`, or `d`) are false

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Booking duration (condition c)
- Arrival time relative to check-in date (condition d)
- Meeting schedule (condition a)
- Intercity transportation type (condition b)

## Workflow
1. [reuse skill: condition-evaluation-workflow | when: conditions a, b, c are evaluated | provides: condition priority]
2. If condition **c** is the first true condition, select **Hechuan Hotel**
3. If condition **c** is false, delegate to other hotel selection skills

## Verification
- Confirm condition `c` is evaluated before other conditions
- Validate Hechuan Hotel is selected only when `c` is true
- Ensure reuse of the standardized condition-checking workflow

## Constraints / Guardrails
- Only applies when condition `c` is true
- Relies on the condition-evaluation-workflow to prioritize conditions
- Does not handle other hotel selection logic for non-`c` conditions

## Output
- **Hechuan Hotel** when condition `c` is the first true condition
- Delegates to other skills when `c` is false
