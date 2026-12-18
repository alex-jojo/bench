---
name: mx05-h19-priority-evaluation
description: |
  Evaluates email priority using a service failure check and other conditions.
---

# MX05-H19 Priority Evaluation

## Purpose
Determines email priority by first checking for service failure (a), then evaluating other conditions in order.

## When to Use
When assessing email priority under the organization's policy, prioritizing service failures first.

## Inputs / Expected Context
- Email content for analysis
- Priority conditions (a, b, c, d, e, f)

## Workflow
1. [reuse skill: service-failure-p0-trigger | when: service failure detected | provides: P0 override]
2. If service failure (a) is confirmed, assign **P0**.
3. Else, evaluate **Condition 1**: (a OR b) AND (d OR e OR f)
4. If Condition 1 is true, assign **P0**.
5. Else, evaluate **Condition 2**: (b OR c) AND (d OR e OR f)
6. If Condition 2 is true, assign **P1**.
7. Else, evaluate **Condition 3**: (e OR f) AND (d OR e OR f)
8. If Condition 3 is true, assign **P1**.
9. Else, default to **P3**.

## Verification
- Confirm service failure check is performed first
- Validate condition evaluation order matches documented logic
- Ensure P3 is assigned when no conditions are met

## Constraints / Guardrails
- Service failure check (a) takes precedence over all other conditions
- Conditions must be evaluated in stated order
- Default P3 applies only when no conditions are satisfied

## Output
Priority level (P0, P1, or P3)
