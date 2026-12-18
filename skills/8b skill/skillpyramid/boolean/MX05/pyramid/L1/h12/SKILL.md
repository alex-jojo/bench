---
name: mx-mx05-h12
description: |
  Evaluates email priority with service failure check via reusable trigger
---

# Email Priority Evaluation

## Purpose
Determines email priority by first checking for service failure via a reusable trigger, then evaluating other conditions.

## When to Use
When assessing email priority with potential service failure (a) and business impact (b) conditions.

## Inputs / Expected Context
- Email content with potential service failure (a) or business impact (b) indicators
- Deadline (d), executive sender (e), or urgent request (f) indicators

## Workflow
1. [reuse skill: service-failure-p0-trigger | when: service failure detected | provides: P0 trigger]
2. If service failure trigger is true, assign P0 priority immediately
3. If no service failure, check if customer's business is affected (b)
4. If business impact (b) is true, assign P0
5. If no business impact, evaluate deadline (d) or urgent request (f) for P1
6. Default to P2 if no critical conditions are met

## Verification
Confirm P0 is assigned when service failure (a) is detected, P0 for business impact (b), and P1/P2 for other conditions.

## Constraints / Guardrails
- Service failure (a) takes precedence over all other conditions
- Business impact (b) is secondary to service failure
- Deadline (d) and urgency (f) only apply when a and b are false

## Output
Priority level P0, P1, P2, or P3 based on conditions
