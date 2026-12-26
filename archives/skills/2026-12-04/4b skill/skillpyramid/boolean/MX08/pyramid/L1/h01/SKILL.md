---
name: mx-mx08-h01
description: |
  Determine email priority by delegating to a shared priority calculation skill.
---

# MX-mx08-h01

## Purpose
Delegates email priority determination to a shared skill for consistent, reusable logic.

## When to Use
- When evaluating email priority based on service failure (a), customer impact (b), workaround availability (c), executive sender (e), or urgent request (f).

## Inputs / Expected Context
- Email content including service status, customer impact, workaround availability, deadline, sender role, and urgency.

## Workflow
1. [reuse skill: determine-email-priority-based-on-conditions-and-default | when: a | provides: priority determination]
2. [reuse skill: determine-email-priority-based-on-conditions-and-default | when: b | provides: priority determination]
3. [reuse skill: determine-email-priority-based-on-conditions-and-default | when: c | provides: priority determination]
4. [reuse skill: determine-email-priority-based-on-conditions-and-default | when: e or f | provides: priority determination]

## Verification
- Confirm that the reuse reference to the shared skill is applied for all priority calculation steps.
- Ensure the shared skill's logic (a, b, c, e, f) is correctly triggered based on email content.

## Constraints / Guardrails
- The shared skill is only used for priority calculation and not for other email-related tasks.
- Reuse references must match the trigger conditions exactly as defined in the shared skill.

## Output
- **P0**, **P1**, **P2**, or **P3** based on the shared skill's evaluation of email conditions.
