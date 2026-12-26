---
name: MX-mx03-h16
description: |
  **Skill:**
---

When an email from an executive (e) explicitly requests urgent or immediate action (f), prioritize as **P0** by delegating to the shared `executive-urgent-action-p0` rule, overriding all other conditions.

# Executive Urgent Action P0 Priority Rule (MX-mx03-h16)

## Purpose
Trigger P0 priority when an executive explicitly requests urgent action via a shared rule, bypassing other conditions.

## When to Use
When both e (sender is an executive) and f (explicit request for urgent or immediate action) are true.

## Inputs / Expected Context
- e (sender is an executive)
- f (explicit request for urgent or immediate action)

## Workflow
1. [reuse skill: executive-urgent-action-p0 | when: e AND f | provides: P0 priority assignment]
2. Apply the P0 priority immediately, without evaluating other conditions (a, b, c, d).

## Verification
- Confirm e and f are both true in the email.
- Validate that the reuse reference to `executive-urgent-action-p0` correctly assigns P0 priority.

## Constraints / Guardrails
- This rule takes precedence over all other conditions.
- Does not apply if either e or f is false.
- The shared rule must be explicitly referenced for P0 assignment.

## Output
P0 priority assigned via reuse of `executive-urgent-action-p0` rule.
