---
name: mx-email-priority-check
description: |
  Evaluates email priority using service failure, customer impact, and executive urgency factors
---

# Email Priority Evaluation

## Purpose
Evaluates email priority using service failure, customer impact, and executive urgency factors.

## When to Use
- Email contains service failure (a)
- Customer business is affected (b)
- Deadline (d) is present
- Sender is executive (e)
- Urgent request (f) is explicitly stated

## Inputs / Expected Context
- Service failure status (a)
- Customer impact (b)
- Deadline (d)
- Executive sender (e)
- Urgent request (f)
- Workaround availability (c)

## Workflow
1. [reuse skill: executive-urgency-check | when: e or f | provides: P2 priority]
2. If (a AND b) OR (d AND e) OR f is true:
   - Assign P0 priority if deadline (d) is imminent
   - Assign P1 priority if deadline (d) is distant
3. If (a OR b) AND (d OR e) is true:
   - Assign P1 priority
4. If (c AND d) OR (e AND f) is true:
   - Assign P0 priority
5. Default to P3 if none of the above conditions apply

## Verification
- Confirm P2 priority when e or f is true
- Validate P0/P1 assignment based on deadline urgency
- Ensure P3 is default when no critical factors are present

## Constraints / Guardrails
- Executive urgency (e/f) only triggers P2 when no higher-priority conditions (a, b, d) are met
- Deadline (d) overrides service failure (a) only when explicitly stated
- Workaround availability (c) affects priority only when combined with deadline (d)

## Output
Priority level (P0, P1, P2, or P3)
