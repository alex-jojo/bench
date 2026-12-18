---
name: mx-mx06-h11
description: |
  Assign P1 priority when customer business is affected (b) and urgent action is requested (f), after verifying P0 conditions using shared logic.
---

# MX-mx06-h11: P1 Priority for Business Impact with Urgent Request

## Purpose
Assign **P1** priority when the customer's business is affected (b) and urgent action is explicitly requested (f), after confirming that P0 conditions (service failure or customer impact with no workaround) are not met.

## When to Use
- Emails where customer business is impacted (b = true) and urgent action is explicitly requested (f = true)
- Only after confirming that P0 conditions (a or b AND c) are explicitly false

## Inputs / Expected Context
- Email content indicating customer business impact (b)
- Explicit request for urgent action (f)
- Confirmation that service failure (a) or (b AND c) conditions are false

## Workflow
1. [reuse skill: priority-assignment-service-failure | when: service failure or customer impact with no workaround | provides: P0]
   - If P0 is assigned, stop evaluation.
2. If P0 is not assigned, check **b AND f**:
   - If both are true, assign **P1**.
3. Default: Evaluate lower-priority conditions (e.g., deadlines, executive sender).

## Verification
Confirm:
- P0 conditions (a or b AND c) are explicitly false.
- **b** (business impact) and **f** (urgent request) are both true.

## Constraints / Guardrails
- **P0 always overrides P1** if conditions are met.
- Do not assign P1 if P0 conditions are met.
- Ensure **b AND f** are explicitly stated in the email.

## Output
Priority **P1** for emails with business impact (b) and urgent request (f), after confirming P0 conditions are not met.
