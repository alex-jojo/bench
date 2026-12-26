---
name: mx-mx08-h20
description: |
  Determine email priority using a structured condition-checking process, delegating to a standardized priority evaluation skill when applicable.
---

# MX-MX08-H20

## Purpose
Evaluate email priority by checking service failure, customer impact, workaround availability, and deadline conditions in order, delegating to a standardized priority evaluation skill when applicable.

## When to Use
- When an email reports a service failure (a), customer impact (b), or no workaround (c).
- When none of the above conditions apply, use the default priority based on sender role (e) and urgency (f).

## Inputs / Expected Context
- Email content including service status, customer impact, workaround availability, deadline, sender role, and urgency.

## Workflow
1. Check if the email reports a service failure (a). If true, reuse the priority evaluation skill:  
   [reuse skill: determine-email-priority-based-on-conditions-and-default | when: service failure (a) | provides: priority assignment logic]
2. If not, check if the customer's business is affected (b). If true, reuse the priority evaluation skill:  
   [reuse skill: determine-email-priority-based-on-conditions-and-default | when: customer impact (b) | provides: priority assignment logic]
3. If not, check if no workaround is available (c). If true, reuse the priority evaluation skill:  
   [reuse skill: determine-email-priority-based-on-conditions-and-default | when: no workaround (c) | provides: priority assignment logic]
4. If none of the above conditions are met:
   - If the sender is an executive (e) or explicitly asks for urgent action (f), reuse the priority evaluation skill:  
     [reuse skill: determine-email-priority-based-on-conditions-and-default | when: executive (e) or urgent request (f) | provides: priority assignment logic]
   - Otherwise, default to **P3**.

## Verification
- Confirm conditions (a, b, c) are evaluated in order.
- Ensure reuse references to the priority evaluation skill are applied when applicable.
- Validate that the default priority (P3) is used when no conditions or urgent request apply.

## Constraints / Guardrails
- Conditions (a, b, c) must be evaluated in order.
- Reuse references to the priority evaluation skill are only applicable when service failure, customer impact, no workaround, or urgent request conditions are met.
- Default priority (P3) applies when none of the conditions are met and no urgent request is made.

## Output
- **P0**, **P1**, **P2**, or **P3** based on the conditions and default rules.
