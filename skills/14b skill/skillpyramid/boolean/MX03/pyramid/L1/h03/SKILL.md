---
name: mx-mx03-h03
description: |
  Priority assignment with executive-urgent-action-p0 rule reuse
---

# Priority Assignment with Executive Urgent Action Override

## Purpose
Assign P0 priority when an executive explicitly requests urgent action, using the shared executive-urgent-action-p0 rule.

## When to Use
When the sender is an executive (e) and explicitly requests urgent or immediate action (f).

## Inputs / Expected Context
- e (sender is an executive)
- f (explicit request for urgent or immediate action)

## Workflow
[reuse skill: executive-urgent-action-p0 | when: e AND f | provides: P0 priority override]
> If the sender is an executive **AND** explicitly requests urgent or immediate action, prioritize as **P0** via the shared rule.

## Verification
- Confirm e and f are both true in the email.
- Validate that the priority is set to P0 through the reuse reference.
- Ensure no other conditions (a, b, c, d) are evaluated for this rule.

## Constraints / Guardrails
- This rule takes precedence over all other conditions via the shared rule.
- Does not apply if either e or f is false.
- The shared rule's constraints govern override behavior.

## Output
P0 priority assigned via executive-urgent-action-p0 rule reuse.
