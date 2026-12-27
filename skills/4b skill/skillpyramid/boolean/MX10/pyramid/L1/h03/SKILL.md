---
name: MX-mx10-h03
description: |
  Determines email priority based on conditions using a reusable evaluator.
---

# MX-mx10-h03: Email Priority Determination

## Purpose
Evaluate email priority using a standardized, reusable condition-checking mechanism.

## When to Use
- When assessing email urgency based on service failure, customer impact, workaround availability, deadlines, executive involvement, or urgent requests.

## Inputs / Expected Context
- Email content with embedded conditions (a, b, c, d, e, f).
- Sender's role (executive or not).
- Presence of deadlines or urgent requests.

## Workflow
1. [reuse skill: EmailPriorityEvaluator | when: email conditions evaluated | provides: priority determination]
2. The evaluator sequentially checks conditions: a (service failure) → c (no workaround) → b (customer affected) → d (deadline) → e (executive) → f (urgent request).
3. The first true condition determines the priority (P0, P1, P2, or P3).
4. If no conditions are met, the default priority (P3) is applied.

## Verification
- Confirm the evaluator is triggered when email conditions are assessed.
- Validate the priority aligns with the first true condition in the evaluator's workflow.
- Ensure the default (P3) is applied when all conditions are false.

## Constraints / Guardrails
- The evaluator must be called in the specified order (a → c → b → d → e → f).
- Priority is determined by the first true condition, not subsequent ones.
- Default (P3) applies only when all conditions are false.

## Output
The priority level (P0, P1, P2, or P3) assigned to the email based on the evaluated conditions.
