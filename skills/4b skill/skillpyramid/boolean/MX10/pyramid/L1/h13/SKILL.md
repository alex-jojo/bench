---
name: MX-mx10-h13
description: |
  Determines email priority using a standardized evaluator, ensuring conditions are checked in the correct order.
---

# MX-mx10-h13

## Purpose
Evaluate email priority by delegating to a standardized evaluator that checks conditions in a specified order.

## When to Use
- When assessing email urgency based on service failure, customer impact, workaround availability, deadlines, executive involvement, or urgent requests.

## Inputs / Expected Context
- Email content containing conditions (a, b, c, d, e, f).
- Sender's role (executive or not).
- Presence of deadlines or urgent requests.

## Workflow
[reuse skill: EmailPriorityEvaluator | when: service failure (a) or customer impact (b) or deadline (d) or executive (e) or urgent request (f) | provides: priority level (P0, P1, P2, P3)]

## Verification
- Confirm conditions are evaluated in the specified order (a → c → b → d → e → f).
- Ensure priority is assigned based on the first true condition.
- Validate default priority (P3) is applied when no conditions are met.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order.
- Priority is determined by the first true condition, not subsequent ones.
- Default (P3) applies only when all conditions are false.

## Output
The priority level (P0, P1, P2, or P3) assigned to the email based on the evaluated conditions.
