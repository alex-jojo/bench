---
name: MX-mx10-h08
description: |
  Determines email priority using a standardized evaluation process.
---

# MX-mx10-h08: Email Priority Determination

## Purpose
Delegate email priority determination to a standardized evaluator using defined conditions.

## When to Use
- When assessing email urgency based on service failure, customer impact, workaround availability, deadlines, executive involvement, or urgent requests.

## Inputs / Expected Context
- Email content containing conditions (a, b, c, d, e, f).
- Sender's role (executive or not).
- Presence of deadlines or urgent requests.

## Workflow
[reuse skill: EmailPriorityEvaluator | when: email contains conditions (a, b, c, d, e, f) | provides: priority determination]

## Verification
- Confirm conditions are evaluated in the specified order (a → c → b → d → e → f).
- Ensure priority is assigned based on the first true condition.
- Validate default priority (P3) is applied when no conditions are met.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order (a → c → b → d → e → f).
- Priority is determined by the first true condition, not subsequent ones.
- Default (P3) applies only when all conditions are false.

## Output
The priority level (P0, P1, P2, or P3) assigned to the email based on the evaluated conditions.
