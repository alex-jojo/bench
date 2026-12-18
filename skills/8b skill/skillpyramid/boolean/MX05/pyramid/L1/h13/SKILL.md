---
name: mx05-h13-priority-evaluation
description: |
  Evaluates email priority using a reusable service failure check and condition-based prioritization.
---

# Email Priority Evaluation

## Purpose
Determines email priority by first checking for service failures (a) and then evaluating other conditions in order of urgency.

## When to Use
When assessing email priority under organizational policies, after verifying service failure (a) via a dedicated check.

## Inputs / Expected Context
- Email content for priority evaluation
- Reuse of service-failure-p0-trigger to confirm service failure (a)

## Workflow
1. [reuse skill: service-failure-p0-trigger | when: service failure (a) | provides: P0 trigger]
   - If service failure (a) is confirmed, assign **P0** and exit.
2. If no service failure, evaluate next conditions:
   - Check if (b AND c) is true (business impact + no workaround) → assign **P0**
   - Else, check if (d AND e) OR f is true (deadline + executive sender OR explicit urgent request) → assign **P2**
   - Else, default to **P3**

## Verification
Confirm:
- P0 is assigned for service failures (a)
- P0 is assigned for business impact (b) + no workaround (c)
- P2 is assigned for urgent requests (f) or deadline/executive (d AND e)
- P3 is assigned for no high-priority conditions

## Constraints / Guardrails
- Prioritizes service failure (a) above all other conditions
- Maintains original condition evaluation order for non-service failure cases
- Requires standalone service-failure-p0-trigger skill for accurate a detection

## Output
Priority level (P0, P2, or P3)
