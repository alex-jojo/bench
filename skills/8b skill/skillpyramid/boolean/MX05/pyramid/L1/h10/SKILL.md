---
name: mx-mx05-h10
description: |
  Evaluates email priority based on deadline, urgent request, or service failure. Uses a reusable check for service failure (a) to trigger P0 priority.
---

# Email Priority Evaluation

## Purpose
Determines email priority by checking for service failure (a), deadline (d), or urgent request (f). Uses a reusable service failure check for consistency.

## When to Use
When evaluating email priority and determining if service failure (a), deadline (d), or urgent request (f) applies.

## Inputs / Expected Context
- Email content with potential service failure (a), deadline (d), or urgent request (f)
- Context indicating whether service failure is explicitly reported

## Workflow
1. [reuse skill: service-failure-p0-trigger | when: service failure (a) | provides: P0 trigger]
   - If service failure is confirmed, assign P0 priority.
2. If service failure is not confirmed, check if deadline (d) is explicitly stated. If yes, assign P0.
3. If no deadline, check if urgent request (f) is explicitly stated. If yes, assign P0.
4. If none of the above, default to P3 priority.

## Verification
Confirm the email contains service failure (a), deadline (d), or urgent request (f) and priority is set accordingly.

## Constraints / Guardrails
- Only applies when service failure (a) is explicitly reported.
- Prioritizes service failure (a) over other conditions when applicable.
- Uses standard priority logic for deadlines (d) and urgent requests (f).

## Output
Priority level P0 (if service failure, deadline, or urgent request), otherwise P3
