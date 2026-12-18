---
name: mx05-h18-priority-determination
description: |
  Determines email priority using a shared service failure check and fallback conditions.
---

# Email Priority Determination

## Purpose
Evaluates email priority by first checking for service failure (a) via a shared skill, then applying fallback conditions for P1 or P2.

## When to Use
When assessing email priority with potential service failure (a), deadline (d), or workaround (c) factors.

## Inputs / Expected Context
- Email content with potential service failure (a), deadline (d), workaround (c), executive sender (e), or urgency (f) indicators

## Workflow
1. [reuse skill: service-failure-p0-trigger | when: email contains service failure (a) | provides: P0 trigger]
   - If service failure (a) is confirmed, assign P0 priority
2. If no service failure, check for customer impact (b) - assign P0 if true
3. If no customer impact, check for deadline (d) or no workaround (c) - assign P1 if true
4. If no deadline/workaround, check for executive sender (e) or urgency (f) - assign P1 if true
5. Default to P2 for all other cases

## Verification
Confirm priority follows this order: service failure (a) → customer impact (b) → deadline/workaround (c/d) → executive/urgency (e/f) → default P2

## Constraints / Guardrails
- Strict priority order: a > b > c/d > e/f
- Service failure check must use the shared skill for consistency
- Does not handle P3 cases (no priority factors)

## Output
Priority level P0, P1, or P2 based on condition matching
