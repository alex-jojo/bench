---
name: mx-mx05-h09
description: |
  Determines email priority based on urgency, service failure, and business impact.
---

# Email Priority Evaluation

## Purpose
Evaluates email priority by checking for urgent requests, service failures, and business impact to assign P0-P3 levels.

## When to Use
When assessing email priority with conditions like executive sender, urgent requests, service failures, or deadlines.

## Inputs / Expected Context
- Email content with potential triggers: executive sender (e), urgent request (f), service failure (a), business impact (b), deadline (d), or no workaround (c)

## Workflow
1. [reuse skill: service-failure-p0-trigger | when: service failure (a) | provides: P0 priority]
   - If service failure detected, assign **P0** immediately
2. Check if sender is executive (e) or request urgent action (f) - assign **P1**
3. If deadline (d) is specified, override to **P1**
4. If no workaround (c) exists, assign **P1**
5. If none of the above, assign **P3**

## Verification
Confirm priority is set to P0 for service failures, P1 for urgency/deadlines, and P3 for standard cases.

## Constraints / Guardrails
- P0 overrides all other conditions when service failure (a) is confirmed
- Deadline (d) and no workaround (c) only apply when service failure (a) is false
- Executive sender (e) and urgent request (f) are independent triggers for P1

## Output
Priority level P0, P1, or P3 based on email content analysis
