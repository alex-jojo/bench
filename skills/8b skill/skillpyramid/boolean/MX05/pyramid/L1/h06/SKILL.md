---
name: mx-mx05-h06
description: |
  Evaluates email priority based on service failure (a), no workaround (c), and deadline (d) conditions, with service failure taking precedence.
---

# Email Priority Evaluation

## Purpose
Determines email priority by first checking for service failure (a), then evaluating no workaround (c) and deadline (d) conditions.

## When to Use
When assessing email priority with potential service failure, no workaround, or deadline factors.

## Inputs / Expected Context
- Email content containing potential service failure (a), no workaround (c), or deadline (d) indicators

## Workflow
1. [reuse skill: service-failure-p0-trigger | when: service failure (a) | provides: P0 priority]
2. If service failure (a) is confirmed, assign P0 priority.
3. Else, check if no workaround (c) is present - assign P1 if true.
4. Else, check for deadline (d) - assign P2 if true.
5. Default to P3 if none of the above conditions apply.

## Verification
Confirm service failure (a) is checked first, then no workaround (c), then deadline (d) in priority evaluation.

## Constraints / Guardrails
- Service failure (a) takes precedence over other conditions
- Maintains original logic for no workaround (c) and deadline (d) when a is false
- Does not consider executive sender (e) or explicit urgency requests (f) unless a is false

## Output
Priority level (P0-P3) based on service failure, no workaround, and deadline conditions
