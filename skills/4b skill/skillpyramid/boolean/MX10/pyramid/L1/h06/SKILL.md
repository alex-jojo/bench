---
name: MX-mx10-h06
description: |
  Determines email priority by delegating to the EmailPriorityEvaluator skill to assess conditions in sequence.
---

# MX-mx10-h06: Service Failure & Customer Impact

## Purpose
Delegate email priority evaluation to a standardized process that checks conditions in a defined order.

## When to Use
- When an email reports a service failure and the customer's business is affected.
- When the priority depends on a sequence of conditions (a, c, b, d, e, f) evaluated in order.

## Inputs / Expected Context
- Email content indicating service failure (a) and customer impact (b).
- Sender's role (executive or not).
- Presence of deadlines or urgent requests.

## Workflow
[reuse skill: EmailPriorityEvaluator | when: service failure and customer impact | provides: priority determination]
The skill delegates to the EmailPriorityEvaluator to evaluate conditions in the order: a (service failure) → c (no workaround) → b (customer affected) → d (deadline) → e (executive sender) → f (urgent request). The first true condition dictates the priority, with P0 for service failure and P3 as default.

## Verification
- Confirm the EmailPriorityEvaluator is called with the correct conditions.
- Validate that the first true condition in the sequence determines the priority.
- Ensure the default (P3) is applied only when all conditions are false.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order (a → c → b → d → e → f).
- Priority is determined by the first true condition, not subsequent ones.
- The reuse reference ensures consistency across skills.

## Output
The priority level (P0, P1, P2, or P3) assigned to the email based on the evaluated conditions.
