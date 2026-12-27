---
name: MX-mx10-h18
description: |
  Determines email priority using a standardized evaluator for service failure and customer impact scenarios.
---

# MX-mx10-h18: Service Failure Impact Priority

## Purpose
Delegate email priority determination to a standardized evaluator when service failure and customer impact conditions are met.

## When to Use
- When an email reports a service failure (a) and the customer's business is affected (b)
- When the first true condition in the priority evaluation sequence is a or b
- When the email's priority requires standardized condition-based assessment

## Inputs / Expected Context
- Email content containing service failure (a) and customer impact (b) indicators
- Sender's role (executive or not)
- Presence of deadlines or urgent requests
- Workaround availability (c)
- Deadline (d)

## Workflow
[reuse skill: EmailPriorityEvaluator when: (a AND b) OR c provides: priority determination]
1. Evaluate the email against the standardized priority conditions in sequence (a → c → b → d → e → f)
2. Assign priority based on the first true condition or default (P3)
3. For service failure (a) and customer impact (b) scenarios, the priority is automatically set to P0

## Verification
- Confirm the reuse reference correctly delegates to the EmailPriorityEvaluator
- Validate that the standardized condition order is preserved
- Ensure P0 is assigned when both a and b are true
- Verify that the default (P3) applies only when no conditions are met

## Constraints / Guardrails
- The reuse reference must be triggered only when a or b are true
- The EmailPriorityEvaluator's condition order must remain unchanged
- The original logic for a and b being true to trigger P0 must be preserved
- No modifications to the EmailPriorityEvaluator's workflow allowed

## Output
The priority level (P0, P1, P2, or P3) assigned to the email based on the evaluated conditions
