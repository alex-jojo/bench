---
name: MX-mx03-h04
description: |
  Assign P0 when no workaround is available (c), or when executive sender requests urgent action (e and f).
---

# No Workaround P0 Priority Rule

## Purpose
Trigger P0 priority when no workaround is available (c) or when an executive explicitly requests urgent action (e and f).

## When to Use
When either:
- No workaround is available (c), or
- Sender is an executive (e) and explicitly requests urgent action (f)

## Inputs / Expected Context
- c (no workaround available)
- e (sender is an executive)
- f (explicit request for urgent or immediate action)

## Workflow
1. [reuse skill: executive-urgent-action-p0 | when: e and f | provides: P0 priority]
2. If the above reuse reference triggers, assign P0 immediately.
3. If not, check if no workaround is available (c).
4. If c is true, assign P0.
5. If neither condition is met, evaluate other priority rules.

## Verification
- Confirm c is true or e/f are true in the email.
- Validate P0 is assigned when either condition is met.

## Constraints / Guardrails
- Executive-urgent condition (e and f) takes precedence over c.
- Does not apply if both e/f and c are false.

## Output
P0 priority assigned when conditions are met.
