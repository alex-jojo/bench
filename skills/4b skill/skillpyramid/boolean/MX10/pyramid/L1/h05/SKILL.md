---
name: MX-mx10-h05
description: |
  Determines email priority by delegating to the EmailPriorityEvaluator skill for condition-based assessment.
---

# MX-mx10-h05: Email Priority Determination

## Purpose
Evaluate email priority using the EmailPriorityEvaluator skill to assess conditions related to service failure, customer impact, deadlines, and executive involvement.

## When to Use
- When assessing email urgency based on service failure, customer business impact, workaround availability, deadlines, executive senders, or urgent requests.

## Inputs / Expected Context
- Email content containing conditions (a, b, c, d, e, f).
- Sender's role (executive or not).
- Presence of deadlines or urgent requests.

## Workflow
[reuse skill: EmailPriorityEvaluator | when: a, b, c, d, e, f | provides: priority determination based on condition order]

## Verification
- Confirm that the EmailPriorityEvaluator is correctly invoked with the relevant conditions.
- Validate that the priority is assigned according to the first true condition in the specified order.
- Ensure the default priority (P3) is applied when no conditions are met.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order (a → c → b → d → e → f).
- Priority is determined by the first true condition, not subsequent ones.
- Default (P3) applies only when all conditions are false.

## Output
The priority level (P0, P1, P2, or P3) assigned to the email based on the evaluated conditions.
