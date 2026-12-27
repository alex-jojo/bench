---
name: MX-mx10-h12
description: |
  Determines email priority based on predefined conditions using a reusable evaluator.
---

# MX-mx10-h12: Email Priority Determination

## Purpose
Delegate email priority evaluation to a standardized analyzer using condition-based logic.

## When to Use
- When assessing email urgency based on service failure, workaround availability, or other defined criteria.

## Inputs / Expected Context
- Email content containing conditions (a, b, c, d, e, f).
- Sender's role (executive or not).
- Presence of deadlines or urgent requests.

## Workflow
1. [reuse skill: EmailPriorityEvaluator | when: condition c (no workaround) is true | provides: priority determination based on condition order]
2. Assign priority P2 if condition c is true.
3. Default to P3 if no conditions are met.

## Verification
- Confirm the reuse reference correctly delegates to the evaluator.
- Validate that condition c takes precedence over other conditions.
- Ensure priority is assigned according to the specified condition hierarchy.

## Constraints / Guardrails
- The reuse reference only activates when condition c is true.
- The evaluator's condition order (a → c → b → d → e → f) must be preserved.
- Default (P3) applies only when all conditions are false.

## Output
The priority level (P0, P1, P2, or P3) assigned to the email based on evaluated conditions.
