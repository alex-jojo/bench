---
name: service-failure-p0-trigger
description: |
  Detects explicit service failure reports and triggers P0 priority assignment.
---

# Service Failure P0 Trigger

## Purpose
Identifies emails explicitly reporting service failures (a) and assigns P0 priority, overriding all other conditions.

## When to Use
When evaluating email priority and a service failure (a) is explicitly stated in the email content.

## Inputs / Expected Context
- Email content containing explicit mention of service failure (a)

## Workflow
1. Check if the email explicitly reports a service failure (a).
2. If true, assign **P0** priority immediately and exit.
3. If false, return no priority assignment for further evaluation.

## Verification
Confirm the email explicitly states a service failure (a) and priority is set to P0. Validate no other conditions are evaluated when (a) is true.

## Constraints / Guardrails
- Only applies when service failure (a) is explicitly reported in the email.
- Overrides all other priority conditions (b, c, d, e, f) when (a) is true.
- Does not evaluate or consider other conditions if (a) is confirmed.

## Output
Priority level **P0** if service failure (a) is explicitly reported; otherwise, no priority assignment.

[reuse skill: service-failure-p0-trigger | when: service failure detected | provides: P0 priority assignment]
