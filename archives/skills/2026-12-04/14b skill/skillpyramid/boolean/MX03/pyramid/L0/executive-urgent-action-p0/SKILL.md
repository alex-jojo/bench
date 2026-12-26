---
name: executive-urgent-action-p0
description: |
  Assign P0 priority when the sender is an executive and explicitly requests urgent action.
---

# Executive Urgent Action P0 Priority Rule

## Purpose
Trigger P0 priority when an executive explicitly requests urgent action, overriding other conditions.

## When to Use
When both e (sender is an executive) and f (explicit request for urgent or immediate action) are true.

## Inputs / Expected Context
- e (sender is an executive)
- f (explicit request for urgent or immediate action)

## Workflow
1. Check if the sender is an executive (e).
2. Check if the sender explicitly requests urgent or immediate action (f).
3. If both e and f are true, assign P0 priority immediately.
4. Do not evaluate other conditions (a, b, c, d) for this rule.

## Verification
- Confirm e and f are both true in the email.
- Validate that the priority is set to P0 without further evaluation.

## Constraints / Guardrails
- This rule takes precedence over all other conditions.
- Does not apply if either e or f is false.

## Output
P0 priority assigned.

[reuse skill: executive-urgent-action-p0 | when: e AND f | provides: P0 priority]
