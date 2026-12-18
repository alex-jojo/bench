---
name: mx-mx05-h05
description: |
  Determines email priority by first checking for service failure (a) via a reusable skill, then evaluating executive sender (e), urgent request (f), and business impact (b) conditions.
---

# Email Priority Evaluation

## Purpose
Determines email priority by first checking for service failure (a) via a reusable skill, then evaluating executive sender (e), urgent request (f), and business impact (b) conditions.

## When to Use
When evaluating email priority and service failure (a) is not explicitly stated.

## Inputs / Expected Context
- Email content with potential executive sender (e), urgent request (f), or business impact (b)
- No explicit mention of service failure (a)

## Workflow
1. [reuse skill: service-failure-p0-trigger | when: service failure (a) | provides: P0 priority]
2. If service failure check returns false, evaluate:
   - If sender is executive (e) AND email requests urgent action (f), assign P0
   - If business impact (b) is present but no workaround (c), assign P1
   - If deadline (d) is near, assign P1
   - Default to P3 if none of the above conditions apply

## Verification
Confirm service failure check is delegated to the reusable skill, and priority is determined by the remaining conditions in order.

## Constraints / Guardrails
- Prioritizes service failure check before other conditions
- Maintains original logic for executive requests and business impact
- Does not consider workaround availability (c) unless business impact (b) is present

## Output
Priority level P0, P1, or P3 based on evaluated conditions
