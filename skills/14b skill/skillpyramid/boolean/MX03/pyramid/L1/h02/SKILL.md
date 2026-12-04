---
name: mx-mx03-h02
description: |
  Determine priority based on service failure, business impact, and urgency using the Executive Urgent Action P0 Priority Rule for override.
---

# Priority Determination with Executive Urgency Override

## Purpose
Evaluate email priority by checking for service failure (a), business impact (b), workaround availability (c), and urgency (f), with an override for executive-sender urgency requests handled via the [reuse skill: executive-urgent-action-p0 | when: e and f | provides: assign P0].

## When to Use
When analyzing emails with potential service failures, business impacts, or urgent requests, especially when the sender is an executive.

## Inputs / Expected Context
- a (service failure)
- b (business impact)
- c (no workaround)
- d (deadline stated)
- e (executive sender)
- f (urgent request)

## Workflow
1. [reuse skill: executive-urgent-action-p0 | when: e and f | provides: assign P0]
2. If (a AND b AND c) is true:
   a. If f is true, prioritize P1 over P0.
   b. If d is true, prioritize P0.
3. If f is true without (a AND b AND c), prioritize P1.
4. Otherwise, apply default priority rules.

## Verification
- Confirm e and f status for executive override via the shared rule.
- Validate (a, b, c, d) conditions for P0/P1 decisions.
- Ensure P0 is only assigned when (a AND b AND c AND d) or when e and f are true.

## Constraints / Guardrails
- Executive urgency (e and f) takes precedence over all other conditions.
- P0 requires either (a AND b AND c AND d) or (e AND f).
- P1 is reserved for (a AND b AND c AND f) without d.

## Output
Assigned priority (P0, P1, P2, or P3) based on evaluated conditions.
