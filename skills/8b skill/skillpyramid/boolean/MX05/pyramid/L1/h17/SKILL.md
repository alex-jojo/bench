---
name: mx-mx05-h17
description: |
  Determines email priority using a reusable service failure check and evaluates remaining conditions.
---

# Email Priority Evaluation

## Purpose
Evaluates email priority by first checking for service failure (a) via a reusable skill, then assessing other conditions.

## When to Use
When determining priority for an email with potential service failure (a) or other urgency indicators.

## Inputs / Expected Context
- Email content with potential service failure (a), customer impact (b), deadline (d), or executive sender (e)
- Task-specific constraints from organizational policy

## Workflow
1. [reuse skill: service-failure-p0-trigger | when: service failure reported | provides: P0 check]
2. If P0 is not assigned, evaluate customer business impact (b) and deadline (d) for P1 consideration
3. Check for executive sender (e) or urgent request (f) for potential P1 escalation
4. If no urgent conditions, default to P2 or P3 based on organizational guidelines

## Verification
Confirm service failure check is delegated correctly and remaining conditions are evaluated in sequence.

## Constraints / Guardrails
- Must use the service failure check as the first condition
- Maintains original policy hierarchy for condition evaluation
- Preserves task-specific handling of deadlines and executives

## Output
Priority level (P0, P1, P2, or P3) based on condition evaluation
