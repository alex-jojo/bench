---
name: mx-mx08-h03
description: |
  Determine email priority using a standardized condition-checking process with a reuse reference to the priority determination logic.
---

# MX-mx08-h03: Email Priority Determination

## Purpose
Evaluate email priority using a structured condition-checking process, delegating complex logic to a canonical skill for consistency and reusability.

## When to Use
- When assessing email urgency based on service failure, customer impact, workaround availability, deadline, sender role, and urgency factors.
- When the email's priority needs to be determined according to the standardized conditions and default rules.

## Inputs / Expected Context
- Email content including service status, customer impact, workaround availability, deadline, sender role, and urgency.

## Workflow
1. Check if the email reports a service failure (a). If true, assign **P0**.
2. If not, check if the customer's business is affected (b). If true, assign **P1**.
3. If not, check if no workaround is available (c). If true, assign **P2**.
4. If none of the above conditions are met:
   [reuse skill: determine-email-priority-based-on-conditions-and-default | when: sender is executive (e) or urgent request (f) | provides: priority determination logic]
   - The canonical skill handles the remaining logic, including checking sender role (e) and urgency (f) to determine the final priority.

## Verification
- Confirm conditions (a, b, c) are evaluated in order.
- Ensure reuse reference to the canonical skill is applied when sender is executive (e) or urgent request (f) is present.

## Constraints / Guardrails
- Conditions (a, b, c) must be evaluated in order.
- Reuse reference to the canonical skill is only applicable when sender is executive (e) or urgent request (f) is present.
- Default priority (P3) applies when none of the conditions are met and no urgent request is made.

## Output
- **P0**, **P1**, **P2**, or **P3** based on the conditions and default rules.
