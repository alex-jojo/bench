---
name: mx-mx08-h08
description: |
  Determine email priority by evaluating service failure, customer impact, workaround availability, and executive/urgent request factors in order, with a default priority when no conditions apply.
---

# Determine Email Priority Based on Conditions and Default

## Purpose
Evaluate email priority using a structured condition-checking process to determine urgency based on service failure, customer impact, workaround availability, and executive/urgent request factors.

## When to Use
- When an email reports a service failure (a), customer impact (b), or no workaround (c).
- When none of the above conditions apply, use the default priority based on the sender's role (e) and urgency (f).

## Inputs / Expected Context
- Email content including service status, customer impact, workaround availability, deadline, sender role, and urgency.

## Workflow
1. Check if the email reports a service failure (a). If true, assign **P0**.
2. If not, check if the customer's business is affected (b). If true, assign **P1**.
3. If not, check if no workaround is available (c). If true, assign **P2**.
4. If none of the above conditions are met:
   [reuse skill: determine-email-priority-based-on-conditions-and-default | when: sender is an executive (e) or explicitly asks for urgent action (f) | provides: priority determination logic]
   - If the sender is an executive (e) or explicitly asks for urgent action (f), reuse the logic from **determine-email-priority-based-on-conditions-and-default**.
   - Otherwise, default to **P3**.

## Verification
- Confirm conditions (a, b, c) are evaluated in order.
- Ensure reuse reference to **determine-email-priority-based-on-conditions-and-default** is applied when sender is an executive (e) or explicitly asks for urgent action (f).

## Constraints / Guardrails
- Conditions (a, b, c) must be evaluated in order.
- Reuse reference to **determine-email-priority-based-on-conditions-and-default** is only applicable when sender is an executive (e) or explicitly asks for urgent action (f).
- Default priority (P3) applies when none of the conditions are met and no urgent request is made.

## Output
- **P0**, **P1**, **P2**, or **P3** based on the conditions and default rules.
