---
name: ht-ht08-h06
description: |
  Selects Songting Hotel when condition c (three consecutive nights) is true by delegating to the standardized condition evaluation workflow.
---

# Hotel Selection for Three Consecutive Nights

## Purpose
Selects **Songting Hotel** when the booking covers three consecutive nights (condition c) by delegating to the standardized condition evaluation workflow.

## When to Use
- When evaluating hotel selection based on booking duration
- When condition c (three consecutive nights) is true
- When delegating to the shared condition evaluation workflow

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Booking duration (condition c)
- Condition evaluation results from shared workflow

## Workflow
1. [reuse skill: condition-evaluation-workflow | when: condition c is true | provides: hotel selection]
2. If condition c is the first true condition in the evaluation:
   - Return **Songting Hotel** as the selected option
3. If condition c is not true, defer to the shared workflow's fallback logic

## Verification
- Confirm the shared workflow is invoked for condition evaluation
- Validate **Songting Hotel** is selected when condition c is true
- Ensure no direct condition checks remain in the workflow

## Constraints / Guardrails
- Only applies when condition c is explicitly true
- Relies on the shared workflow for condition ordering and fallback
- Does not handle other conditions (a, b, d, e, f)
- Assumes condition c is mutually exclusive with other conditions in this context

## Output
- **Songting Hotel** when condition c is the first true condition
- Fallback hotel from shared workflow if all conditions are false
