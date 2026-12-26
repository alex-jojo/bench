---
name: mx-mx08-h11
description: |
  Determine email priority using a structured condition-checking process with reuse of the priority determination logic.
---

# Determine Email Priority with Reuse

## Purpose
Evaluate email priority using a structured condition-checking process, delegating to a shared priority determination skill when applicable.

## When to Use
- When an email contains a deadline (d), is from an executive (e), or explicitly requests urgent action (f).
- When the shared priority logic is required for decision-making.

## Inputs / Expected Context
- Email content including service status, customer impact, workaround availability, deadline, sender role, and urgency.

## Workflow
1. Check if the email explicitly states a deadline (d). If true, reuse [reuse skill: determine-email-priority-based-on-conditions-and-default | when: deadline | provides: priority logic].
2. If not, check if the sender is an executive (e) or explicitly asks for urgent action (f). If true, reuse [reuse skill: determine-email-priority-based-on-conditions-and-default | when: executive or urgent request | provides: priority logic].
3. If none of the above conditions are met, default to P3.

## Verification
- Confirm that the shared priority logic is applied when sender is an executive (e) or urgent request (f).
- Ensure the reuse reference is correctly placed in the workflow.

## Constraints / Guardrails
- Reuse of the shared skill is only applicable when sender is an executive (e) or urgent request (f).
- Default priority (P3) applies when no conditions are met and no urgent request is made.

## Output
- **P0**, **P1**, **P2**, or **P3** based on the conditions and reuse of the shared priority logic.
