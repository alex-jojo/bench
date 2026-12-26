---
name: MX-mx03-h11
description: |
  Assign P0 when service failure (a) and no workaround (c) are true, and executive-urgent-action-p0 rule applies.
---

# Service Failure with Executive Urgent Request P0 Rule

## Purpose
Assign P0 priority when a service failure (a) and no workaround (c) exist, and the sender is an executive requesting urgent action (e and f).

## When to Use
When:
- a (service failure) is true
- c (no workaround) is true
- [reuse skill: executive-urgent-action-p0 | when: e and f | provides: P0 trigger]

## Inputs / Expected Context
- a (email reports service failure)
- c (no workaround available)
- e (sender is an executive)
- f (explicit request for urgent action)

## Workflow
1. Confirm a (service failure) and c (no workaround) are both true.
2. Validate the executive-urgent-action-p0 rule via [reuse skill: executive-urgent-action-p0 | when: e and f | provides: P0 trigger].
3. If all conditions are met, assign P0 priority immediately.

## Verification
- Confirm a and c are true in the email context.
- Validate e and f via the executive-urgent-action-p0 reuse reference.
- Ensure P0 is assigned without further evaluation.

## Constraints / Guardrails
- Requires both a and c to be true for this rule to apply.
- Depends on the executive-urgent-action-p0 skill for e/f validation.
- Does not apply if a or c is false.

## Output
P0 priority assigned when all conditions are met.
