---
name: mx-priority-evaluator
description: |
  Evaluates email priority based on service failure, workaround availability, and urgent requests.
---

# MX Priority Evaluator

## Purpose
Determines email priority (P0-P3) by evaluating service failure, workaround availability, and urgent requests.

## When to Use
When assessing email priority according to organizational policies.

## Inputs / Expected Context
- Email content with potential service failure (a), no workaround (c), or urgent request (f)
- Priority evaluation context

## Workflow
1. [reuse skill: service-failure-p0-trigger | when: service failure (a) | provides: P0 trigger]
2. If service failure (a) is detected, assign **P0** priority and exit.
3. If no workaround (c) is present, assign **P0** priority and exit.
4. Evaluate other conditions (b, d, e, f) in order:
   - If sender is executive (e), assign **P0**.
   - If deadline (d) is imminent, assign **P1**.
   - If customer's business is affected (b), assign **P1**.
   - If no explicit deadline (d) or executive (e), assign **P2**.
5. If no conditions apply, default to **P3**.

## Verification
Confirm service failure (a) triggers P0, no workaround (c) triggers P0, and other conditions are evaluated in order. Validate default P3 when all conditions are false.

## Constraints / Guardrails
- Service failure (a) takes precedence over all other conditions.
- No workaround (c) triggers P0 only when (a) is false.
- Executive (e) and deadline (d) conditions override business impact (b).
- Default to P3 only when (a, b, c, d, e, f) are all false.

## Output
Priority level **P0**, **P1**, **P2**, or **P3**
