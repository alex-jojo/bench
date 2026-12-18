---
name: mx-mx09-h05
description: |
  Assign P0 priority when service failure (a) is reported, using shared executive/service failure check
---

# Service Failure to P0

## Purpose
Assign **P0** priority when an email reports a service failure (a), leveraging shared executive/service failure prioritization logic.

## When to Use
- The email explicitly reports a service failure (a)

## Inputs / Expected Context
- Email content indicating service failure (a)
- Sender role (e) - used by shared logic

## Workflow
1. [reuse skill: check-executive-or-service-failure | when: service failure (a) | provides: P0 trigger]
2. If the shared check returns true, assign **P0**.
3. If the shared check returns false, evaluate other conditions (b, c, d, f) as per original logic.

## Verification
- Confirm service failure (a) in email content
- Ensure **P0** is assigned when the shared check is true
- Validate fallback conditions when shared check is false

## Constraints / Guardrails
- This condition takes precedence over other priority rules (b, c, d, f) when the shared check is true
- Preserves original fallback logic for non-service failure cases

## Output
- **P0** priority when service failure (a) is reported, or other priority based on fallback conditions
