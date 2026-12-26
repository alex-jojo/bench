---
name: mx-mx08-h12
description: |
  Determine email priority using a structured condition-checking process with reuse of the general priority determination logic.
---

# MX-MX08-H12

## Purpose
Evaluate email priority using a structured condition-checking process that incorporates a general priority determination logic for executive or urgent requests.

## When to Use
- When an email reports a service failure (a), customer impact (b), or no workaround (c).
- When none of the above conditions apply, use the general priority determination logic for executive or urgent requests.

## Inputs / Expected Context
- Email content including service status, customer impact, workaround availability, deadline, sender role, and urgency.

## Workflow
1. Check if the email reports a service failure (a). If true, assign **P0**.
2. If not, check if the customer's business is affected (b). If true, assign **P1**.
3. If not, check if no workaround is available (c). If true, assign **P2**.
4. If none of the above conditions are met:
   [reuse skill: determine-email-priority-based-on-conditions-and-default | when: sender is an executive (e) or explicitly asks for urgent action (f) | provides: general priority determination logic]
   - If the sender is an executive (e) or explicitly asks for urgent action (f), reuse the general priority determination logic.
   - Otherwise, default to **P3**.

## Verification
- Confirm conditions (a, b, c) are evaluated in order.
- Ensure reuse reference to the general priority determination logic is applied when sender is an executive (e) or explicitly asks for urgent action (f).

## Constraints / Guardrails
- Conditions (a, b, c) must be evaluated in order.
- Reuse reference to the general priority determination logic is only applicable when sender is an executive (e) or explicitly asks for urgent action (f).
- Default priority (P3) applies when none of the conditions are met and no urgent request is made.

## Output
- **P0**, **P1**, **P2**, or **P3** based on the conditions and general priority determination logic.
