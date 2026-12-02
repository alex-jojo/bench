---
name: mx-mx08-h14
description: |
  Assign P0 priority when an email reports a service failure, delegating to the general priority determination logic.
---

# MX-MX08-H14

## Purpose
Assign P0 priority to emails reporting service failures by delegating to the general priority determination logic.

## When to Use
- When an email explicitly reports a service failure (a).
- When no other conditions apply, default to the general priority logic.

## Inputs / Expected Context
- Email content indicating service failure (a), customer impact (b), workaround availability (c), sender role (e), and urgency (f).

## Workflow
1. Check if the email reports a service failure (a). If true:
   [reuse skill: determine-email-priority-based-on-conditions-and-default | when: a is true | provides: general priority logic]
2. If no conditions apply, default to P3.

## Verification
- Confirm the reuse reference is applied when a is true.
- Ensure the general priority logic is used for a, b, c, d, e, f conditions.

## Constraints / Guardrails
- Reuse reference is only applicable when a is true.
- Default to P3 if no conditions are met and no urgent request is made.

## Output
- **P0** when a is true, otherwise **P3** based on general priority logic.
