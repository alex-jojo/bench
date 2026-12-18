---
name: mx-mx09-h10
description: |
  Prioritize emails based on deadlines, urgent requests, and executive/service failure checks using reusable conditions.
---

# Email Priority Determination

## Purpose
Determine email priority (P0-P3) by evaluating deadlines, urgent requests, and executive/service failure conditions using reusable atomic skills.

## When to Use
- When assessing email priority according to organizational policies
- When handling emails with deadlines, urgent requests, or executive senders

## Inputs / Expected Context
- Email content with sender role (e), service status (a), deadlines (d), urgency (f)
- Organizational priority rules

## Workflow
1. [reuse skill: check-executive-or-service-failure | when: e or a | provides: P0]
   - If executive sender (e) or service failure (a) is detected, assign **P0**
2. If no P0 trigger:
   - Check for explicit deadline (d) - assign **P1**
   - If no deadline but urgent request (f) - assign **P2**
   - Default to **P3** if none of the above conditions apply

## Verification
- Confirm P0 assignment when executive sender (e) or service failure (a) is present
- Validate P1 for explicit deadlines (d)
- Ensure P2 is assigned for urgent requests (f) without deadlines
- Confirm P3 as default when no conditions apply

## Constraints / Guardrails
- P0 takes precedence over all other conditions
- Deadlines (d) override urgent requests (f) when both are present
- Does not override explicit P0 triggers from executive/service failure checks

## Output
- **P0** for executive senders or service failures
- **P1** for emails with explicit deadlines
- **P2** for urgent requests without deadlines
- **P3** as default priority
