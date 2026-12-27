---
name: MX-mx10-h04
description: |
  Determines email priority using the EmailPriorityEvaluator skill when a service failure is reported.
---

# MX-mx10-h04: Service Failure Priority

## Purpose
Delegate email priority determination to the EmailPriorityEvaluator skill when a service failure is reported.

## When to Use
- When an email reports a service failure (a = true)
- When the priority evaluation requires checking all conditions in sequence

## Inputs / Expected Context
- Email content containing conditions (a, b, c, d, e, f)
- Sender's role (executive or not)
- Presence of deadlines or urgent requests

## Workflow
1. Check if the email reports a service failure (a = true):
   [reuse skill: EmailPriorityEvaluator | when: a = true | provides: priority determination]
2. The EmailPriorityEvaluator evaluates all conditions in sequence (a → c → b → d → e → f) and assigns the appropriate priority.

## Verification
- Confirm the EmailPriorityEvaluator is invoked when a = true
- Validate that the priority is determined based on the first true condition in the sequence
- Ensure the default priority (P3) is applied when no conditions are met

## Constraints / Guardrails
- The reuse reference is only triggered when a = true
- The EmailPriorityEvaluator's condition order must be preserved
- The skill does not re-implement priority logic but delegates to the specialized evaluator

## Output
The priority level (P0, P1, P2, or P3) assigned to the email based on the EmailPriorityEvaluator's evaluation
