---
name: mx-mx06-h03
description: |
  Assign priority based on service failure, customer impact with no workaround, or explicit urgency using shared logic for P0 assignment.
---

# Priority Assignment for Condition Evaluation

## Purpose
Determine email priority by evaluating service failure (a), customer impact with no workaround (b AND c), or explicit urgency (f). Uses shared logic for a and b AND c.

## When to Use
- Emails containing service failure reports (a)
- Emails with customer business impact (b) and no workaround (c)
- Emails with explicit urgent requests (f)

## Inputs / Expected Context
- Email content indicating service failure (a)
- Email content showing customer business impact (b) and no workaround (c)
- Email content requesting urgent action (f)

## Workflow
1. [reuse skill: priority-assignment-service-failure | when: service failure or customer impact with no workaround | provides: P0 assignment]
2. If the above returns P0, finalize priority as P0.
3. If not, check for explicit urgency (f). If true, assign P0.
4. Default to P3 if none of the conditions are met.

## Verification
Confirm the email explicitly states service failure (e.g., "system downtime"), contains both customer impact (e.g., "business operations halted") and no workaround (e.g., "no alternative solution available"), or includes an urgent request (e.g., "act immediately").

## Constraints / Guardrails
- **Service failure (a) and customer impact with no workaround (b AND c) always override urgency (f)**.
- **Explicit urgency (f) only triggers P0 if no higher-priority conditions are met**.
- Do not assign P0 if service failure is implied but not explicitly stated.

## Output
Priority **P0** for service failure (a), customer impact with no workaround (b AND c), or explicit urgency (f). Default to **P3** if none apply.
