---
name: MX-mx10-h16
description: |
  Determines email priority using a standardized evaluator skill for consistent and defensible decision-making.
---

# MX-mx10-h16 Email Priority Determination

## Purpose
Delegate email priority evaluation to a standardized skill that ensures consistent application of priority rules across all emails.

## When to Use
- When assessing email urgency based on service failure, customer impact, workaround availability, deadlines, executive involvement, or urgent requests.

## Inputs / Expected Context
- Email content containing conditions (a, b, c, d, e, f).
- Sender's role (executive or not).
- Presence of deadlines or urgent requests.

## Workflow
1. [reuse skill: EmailPriorityEvaluator | when: conditions a, b, c, d, e, f evaluated | provides: priority determination]
   - The EmailPriorityEvaluator evaluates conditions in order: a (service failure), c (no workaround), b (customer affected), d (deadline), e (executive sender), f (urgent request).
   - The first true condition determines the priority (P0-P3), with P3 as default if none are met.

## Verification
- Confirm the EmailPriorityEvaluator is called with the correct conditions.
- Validate that the first true condition in the evaluator's workflow dictates the priority.
- Ensure the default priority (P3) is applied when no conditions are met.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order (a → c → b → d → e → f).
- Priority is determined by the first true condition, not subsequent ones.
- Default (P3) applies only when all conditions are false.

## Output
The priority level (P0, P1, P2, or P3) assigned to the email based on the evaluated conditions.
