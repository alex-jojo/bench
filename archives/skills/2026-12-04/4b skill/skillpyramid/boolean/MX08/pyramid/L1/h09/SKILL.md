---
name: MX-mx08-h09
description: |
  Determine email priority using a reuse reference to the standardized priority evaluation skill.
---

# MX-mx08-h09

## Purpose
Delegate email priority determination to a standardized, reusable skill that evaluates service failure, customer impact, workaround availability, and executive/urgent request factors.

## When to Use
- When an email reports a service failure (a), customer impact (b), or no workaround (c).
- When none of the above conditions apply, use the default priority based on the sender's role (e) and urgency (f).

## Inputs / Expected Context
- Email content including service status, customer impact, workaround availability, deadline, sender role, and urgency.

## Workflow
[reuse skill: determine-email-priority-based-on-conditions-and-default | when: email content includes service status, customer impact, workaround availability, deadline, sender role, and urgency | provides: priority determination based on conditions and default rules]

## Verification
- Confirm conditions (a, b, c) are evaluated in order.
- Ensure reuse reference to determine-email-priority-based-on-conditions-and-default is applied when sender is an executive (e) or explicitly asks for urgent action (f).

## Constraints / Guardrails
- Conditions (a, b, c) must be evaluated in order.
- Reuse reference to determine-email-priority-based-on-conditions-and-default is only applicable when sender is an executive (e) or explicitly asks for urgent action (f).
- Default priority (P3) applies when none of the conditions are met and no urgent request is made.

## Output
- **P0**, **P1**, **P2**, or **P3** based on the conditions and default rules.
