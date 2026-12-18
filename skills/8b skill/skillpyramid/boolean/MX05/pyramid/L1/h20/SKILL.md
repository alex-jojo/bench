---
name: mx-mx05-h20
description: |
  Evaluates email priority using a reusable service failure check and additional conditions.
---

# Email Priority Evaluation

## Purpose
Determines email priority by first checking for service failure (a) via a reusable skill, then evaluating other conditions.

## When to Use
When assessing email priority with potential service failure (a), business impact (b), or urgent requests (f).

## Inputs / Expected Context
- Email content with potential service failure (a), business impact (b), or urgent request (f)
- Reuse of service-failure-p0-trigger skill

## Workflow
1. [reuse skill: service-failure-p0-trigger | when: service failure (a) | provides: P0 priority]
2. If P0 not triggered, evaluate (d OR e OR f) for further escalation.
3. If no urgent conditions, default to P3.

## Verification
Confirm service failure check is delegated to service-failure-p0-trigger, and other conditions are evaluated sequentially.

## Constraints / Guardrails
- Must reuse service-failure-p0-trigger for service failure checks
- Maintains original logic for executive requests (e) and deadlines (d)

## Output
Priority level (P0, P1, P2, or P3)
