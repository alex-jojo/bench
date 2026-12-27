---
name: MX-mx10-h02
description: |
  Evaluates email priority using the EmailPriorityEvaluator skill to determine the first true condition in the specified order, applying default priority when none are met.
---

# MX-mx10-h02

## Purpose
Determine the priority of an email by delegating to the EmailPriorityEvaluator skill, which systematically checks conditions in order and applies the first true condition's priority or default.

## When to Use
- When evaluating email urgency based on service failure, customer impact, workaround availability, deadlines, executive involvement, or urgent requests.

## Inputs / Expected Context
- Email content containing conditions (a, b, c, d, e, f).
- Sender's role (executive or not).
- Presence of deadlines or urgent requests.

## Workflow
[reuse skill: EmailPriorityEvaluator | when: email contains conditions (a, b, c, d, e, f) | provides: priority determination based on first true condition or default]

## Verification
- Confirm that the EmailPriorityEvaluator is correctly referenced and its conditions are evaluated in the specified order.
- Ensure the default priority (P3) is applied when no conditions are met.

## Constraints / Guardrails
- The EmailPriorityEvaluator must be used as specified, with conditions evaluated in the order: a → c → b → d → e → f.
- Priority is determined by the first true condition, not subsequent ones.
- Default (P3) applies only when all conditions are false.

## Output
The priority level (P0, P1, P2, or P3) assigned to the email based on the evaluated conditions.
