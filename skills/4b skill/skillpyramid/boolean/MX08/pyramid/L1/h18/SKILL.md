---
name: mx-mx08-h18
description: |
  Determine email priority using a standardized condition-checking process with a reuse reference to the shared priority determination logic.
---

# MX-MX08-H18

## Purpose
Evaluate email priority by delegating to a standardized condition-checking process for service failure, customer impact, workaround availability, and executive/urgent request factors.

## When to Use
- When an email reports a service failure (a), customer impact (b), or no workaround (c).
- When none of the above conditions apply, use the default priority based on the sender's role (e) and urgency (f).

## Inputs / Expected Context
- Email content including service status, customer impact, workaround availability, deadline, sender role, and urgency.

## Workflow
[reuse skill: determine-email-priority-based-on-conditions-and-default | when: a, b, c, d, e, f | provides: priority]

## Verification
- Confirm conditions (a, b, c) are evaluated in order.
- Ensure reuse reference to the shared priority determination skill is applied for all conditions.

## Constraints / Guardrails
- Conditions (a, b, c) must be evaluated in order.
- Reuse reference is only applicable when conditions (a, b, c) are checked.
- Default priority (P3) applies when none of the conditions are met and no urgent request is made.

## Output
- **P0**, **P1**, **P2**, or **P3** based on the conditions and default rules.
