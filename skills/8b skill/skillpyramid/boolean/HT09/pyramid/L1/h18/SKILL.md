---
name: ht-ht09-h18
description: |
  Selects Hechuan Hotel when condition c is true via shared condition evaluation logic.
---

# Hotel Selection for Three-Night Booking

## Purpose
Selects Hechuan Hotel when the booking covers at least three consecutive nights using shared condition evaluation logic.

## When to Use
When evaluating hotel options for a trip with a booking that spans three or more consecutive nights, delegating to shared condition-checking logic.

## Inputs / Expected Context
- Conditions a, b, c (boolean flags)
- Hotel mapping rules for each condition

## Workflow
[reuse skill: condition-to-hotel-selector | when: condition c is true | provides: Hechuan Hotel selection]
If condition `c` (three consecutive nights) is true, select **Hechuan Hotel** by delegating to the shared condition evaluation workflow. This preserves the standardized condition-checking order (a → b → c) while retaining the specific hotel mapping for condition `c`.

## Verification
Confirm the selected hotel is **Hechuan Hotel** when condition `c` is true and all prior conditions (a, b) are false, with proper delegation to the shared logic.

## Constraints / Guardrails
- Only applies when condition `c` is true and all prior conditions (a, b) are false.
- Must be used in conjunction with the shared condition-to-hotel-selector skill for full logic.
- Does not handle condition evaluation itself; only provides hotel mapping for condition `c`.

## Output
**Hechuan Hotel** when condition `c` is true and all prior conditions are false, via shared condition evaluation logic.
