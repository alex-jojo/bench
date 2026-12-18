---
name: mx-mx10-h11
description: |
  Assigns P0 priority when both service failure (a) and customer impact (b) are confirmed, leveraging shared condition evaluation logic.
---

# MX-mx10-h11

## Purpose
Assigns P0 priority when both service failure (a) and customer impact (b) are detected, leveraging shared condition evaluation logic.

## When to Use
- When evaluating emails with confirmed service failure and customer impact
- When prioritizing tasks with immediate operational consequences

## Inputs / Expected Context
- Email content confirming service failure (a) and customer impact (b)
- Priority levels (P0-P3) as defined by policy

## Workflow
[reuse skill: condition-evaluation-for-priority-assignment | when: (a AND b) | provides: structured priority determination]
If service failure (a) and customer impact (b) are both confirmed, delegate to the shared condition evaluation logic. This prioritization follows the organizational policy's condition evaluation order, ensuring P0 is assigned when both a and b are true.

## Verification
- Confirm P0 assignment when both a and b are true
- Validate delegation to shared condition evaluation logic

## Constraints / Guardrails
- Only applies when both a and b are explicitly confirmed
- Does not override other conditions when additional factors (d, e, f) are present

## Output
- P0 priority designation for emails with confirmed service failure and customer impact
