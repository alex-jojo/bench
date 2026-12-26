---
name: check-meeting-early
description: |
  Delegate to atomic condition check for condition a (meeting starts before 09:00).
---

# Check Meeting Early
## Purpose
Verify if the lead guest's first meeting after check-in starts strictly before 09:00 (condition a) by delegating to the shared atomic condition check.

## When to Use
When evaluating condition a in the hotel selection process.

## Inputs / Expected Context
- Condition identifier: 'a'
- Scheduled check-in date and time
- Meeting start time on the morning after check-in

## Workflow
1. [reuse skill: atomic-condition-check | when: condition a | provides: meeting starts before 09:00 check]
2. Return the boolean result from the atomic condition check.

## Verification
- Confirm the atomic condition check is triggered with the correct condition identifier ('a').
- Validate input data matches the required format for condition a evaluation.

## Constraints / Guardrails
- Only evaluates condition a (meeting starts before 09:00).
- Does not handle other conditions (b-f) or combine multiple checks.

## Output
Boolean value indicating whether condition a is true.
