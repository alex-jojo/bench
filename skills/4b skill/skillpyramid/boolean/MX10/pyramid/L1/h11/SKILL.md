---
name: MX-mx10-h11
description: |
  Determines email priority using a standardized evaluation framework.
---

# MX-mx10-h11: Email Priority Decision

## Purpose
Evaluate email priority using a standardized, condition-based framework that ensures consistent prioritization across different scenarios.

## When to Use
- When assessing urgency based on service failure, customer impact, workaround availability, deadlines, executive involvement, or urgent requests.

## Inputs / Expected Context
- Email content containing conditions (a, b, c, d, e, f).
- Sender's role (executive or not).
- Presence of deadlines or urgent requests.

## Workflow
[reuse skill: EmailPriorityEvaluator | when: email content contains conditions a-f | provides: priority determination based on condition order]
1. The skill delegates to EmailPriorityEvaluator to evaluate conditions in the specified order: a → c → b → d → e → f.
2. The evaluator assigns priority based on the first true condition, with P3 as the default if none apply.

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
