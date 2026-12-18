---
name: priority-assignment-service-failure
description: |
  Assign P0 priority when service failure (a) is reported or when customer impact (b) and no workaround (c) are both present.
---

# Priority Assignment for Service Failure and Customer Impact

## Purpose
Assign **P0** priority when an email explicitly reports a service failure (a) or when the customer's business is affected (b) and no workaround is available (c).

## When to Use
- Emails containing explicit service failure reports (a = true)
- Emails where customer business is blocked (b = true) and no workaround exists (c = true)

## Inputs / Expected Context
- Email content explicitly mentioning service failure (a)
- Email content indicating customer business impact (b) and no workaround (c)

## Workflow
1. **Check for service failure (a):** If the email explicitly states a service failure, assign **P0** immediately.  
2. **Check for customer impact and no workaround (b AND c):** If the customer's business is affected and no workaround exists, assign **P0**.  
3. **Default:** If neither condition is met, proceed to evaluate lower-priority conditions (e.g., deadlines, urgency).

## Verification
Confirm the email explicitly states a service failure (e.g., "system downtime") or contains both customer impact (e.g., "business operations halted") and no workaround (e.g., "no alternative solution available").

## Constraints / Guardrails
- **Service failure (a) always overrides other conditions.**  
- **(b AND c) must both be true to trigger P0.**  
- Do not assign P0 if service failure is implied but not explicitly stated.  

## Output
Priority **P0** for emails with explicit service failure (a) or customer impact (b) with no workaround (c).

[reuse skill: priority-assignment-service-failure | when: service failure or customer impact with no workaround | provides: P0 priority assignment]
