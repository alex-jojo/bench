---
name: EmailPriorityDetermination
description: |
  Determines the priority of an email by delegating to a reusable evaluator skill that checks conditions in sequence.
---

# Email Priority Determination

## Purpose
Determine the priority of an email by delegating to a reusable evaluator skill that checks conditions in sequence.

## When to Use
- When evaluating the urgency of an email based on service failure, customer impact, workaround availability, deadlines, executive involvement, or urgent requests.

## Inputs / Expected Context
- The email content, including any mentioned conditions (a, b, c, d, e, f).
- The sender's role (executive or not).
- The presence of a deadline or urgent request.
- The customer's business impact.
- The availability of a workaround.

## Workflow
[reuse skill: EmailPriorityEvaluator | when: conditions a, b, c, d, e, f are present | provides: priority assignment based on first true condition]

## Verification
- Confirm that the conditions are evaluated in the specified order (a → c → b → d → e → f).
- Ensure that the priority is assigned based on the first true condition.
- Validate default priority (P3) is applied when no conditions are met.

## Constraints / Guardrails
- The conditions must be evaluated in the specified order (a → c → b → d → e → f).
- Priority is determined by the first true condition, not subsequent ones.
- Default (P3) applies only when all conditions are false.

## Output
The priority level (P0, P1, P2, or P3) assigned to the email based on the evaluated conditions.
