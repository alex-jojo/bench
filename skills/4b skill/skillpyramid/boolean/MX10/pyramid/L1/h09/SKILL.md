---
name: MX-mx10-h09
description: |
  Determines the priority of an email using the EmailPriorityEvaluator skill.
---

# MX-mx10-h09

## Purpose
Determine the priority of an email using the EmailPriorityEvaluator skill.

## When to Use
- When evaluating email priority based on the conditions defined in the EmailPriorityEvaluator.

## Inputs / Expected Context
- Email content with conditions a, b, c, d, e, f.
- Sender's role (executive or not).
- Presence of deadlines or urgent requests.

## Workflow
[reuse skill: EmailPriorityEvaluator | when: conditions a, c, b, d, e, f | provides: priority determination]

## Verification
- Confirm that the EmailPriorityEvaluator is used correctly.
- Ensure that the priority is determined based on the first true condition.

## Constraints / Guardrails
- The EmailPriorityEvaluator must be used with the correct conditions.
- The priority is determined based on the first true condition.

## Output
The priority level (P0, P1, P2, or P3) assigned to the email based on the evaluated conditions.
