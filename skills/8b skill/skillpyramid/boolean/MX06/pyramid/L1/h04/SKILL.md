---
name: mx-mx06-h04
description: |
  Assign P0 priority when the customer's business is affected (b = true), delegating to shared logic for service failures (a) or customer impact with no workaround (b AND c).
---

# Priority Assignment for Customer Business Impact

## Purpose
Assign **P0** priority when the customer's business is affected (b = true), delegating to shared logic for service failures (a) or customer impact with no workaround (b AND c).

## When to Use
- Emails where the customer's business is blocked (b = true), regardless of other conditions like deadlines (d) or urgent requests (f).

## Inputs / Expected Context
- Email content indicating the customer's business is affected (b = true).
- Contextual evidence of service failure (a) or customer impact with no workaround (b AND c).

## Workflow
1. **Check for customer business impact (b = true):** If the email explicitly states the customer's work is blocked, delegate to shared priority logic.
   ```text
   [reuse skill: priority-assignment-service-failure | when: b = true | provides: P0 assignment for a or b AND c]
   ```
2. **Default:** If no conditions are met, proceed to evaluate lower-priority conditions (e.g., deadlines, urgency).

## Verification
Confirm the email explicitly states the customer's business is affected (e.g., "operations halted") and use the shared skill to validate P0 assignment.

## Constraints / Guardrails
- **Customer business impact (b = true) always triggers P0**, overriding other conditions.
- **Shared logic handles a (service failure) and b AND c (customer impact with no workaround)** for consistent priority assignment.
- Do not assign P0 if customer impact is implied but not explicitly stated.

## Output
Priority **P0** for emails where the customer's business is affected (b = true), delegating to shared logic for service failures (a) or customer impact with no workaround (b AND c).
