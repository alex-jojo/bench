---
name: MX-mx10-h14
description: |
  Determines email priority using a standardized evaluation process, delegating to the EmailPriorityEvaluator for condition-based prioritization.
---

# MX-mx10-h14: Service Failure Priority

## Purpose
Assign priority to emails reporting service failures by delegating to a standardized evaluation system.

## When to Use
- When an email explicitly reports a service failure (a = true).
- When the priority depends on a sequence of conditions (a, c, b, d, e, f).

## Inputs / Expected Context
- Email content indicating service failure (a = true).
- Sender's role (executive or not).
- Presence of deadlines or urgent requests.

## Workflow
[reuse skill: EmailPriorityEvaluator | when: a = true | provides: priority]

## Verification
- Confirm the reuse reference triggers only when a = true.
- Validate that the EmailPriorityEvaluator correctly applies the priority logic for the first true condition.

## Constraints / Guardrails
- The reuse reference is only active when a = true.
- The EmailPriorityEvaluator's condition order (a → c → b → d → e → f) must remain unchanged.
- Default priority (P3) applies only when no conditions are met.

## Output
The priority level (P0, P1, P2, or P3) assigned to the email based on the evaluated conditions.
