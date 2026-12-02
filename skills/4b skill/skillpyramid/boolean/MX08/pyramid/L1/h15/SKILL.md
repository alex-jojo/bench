---
name: MX-mx08-h15
description: |
  Determine email priority using a standardized condition-checking process, delegating to a general priority evaluation skill when applicable.
---

# MX-mx08-h15: Email Priority Determination

## Purpose
Evaluate email priority by checking service failure conditions and delegating to a generalized priority assessment framework when applicable.

## When to Use
- When an email reports a service failure (a) and the sender is an executive (e).
- When the email's priority logic requires a broader condition-checking process.

## Inputs / Expected Context
- Email content indicating service status, sender role, and urgency factors.

## Workflow
1. Check if the email reports a service failure (**a** is true).  
   [reuse skill: determine-email-priority-based-on-conditions-and-default | when: a is true | provides: priority determination]
2. If the sender is an executive (**e**) and **a** is also true, the general logic handles priority assignment.
3. If no conditions apply, default to **P3** as per the general framework.

## Verification
- Confirm the reuse reference is triggered when **a** is true.
- Ensure the general framework correctly assigns **P0** for service failures.

## Constraints / Guardrails
- The reuse reference only activates when **a** is true.
- The general framework's logic (from determine-email-priority-based-on-conditions-and-default) is used for comprehensive priority evaluation.

## Output
- **P0** if the email reports a service failure (a) and meets other conditions.
- **P3** if no conditions apply and no urgent request is made.
