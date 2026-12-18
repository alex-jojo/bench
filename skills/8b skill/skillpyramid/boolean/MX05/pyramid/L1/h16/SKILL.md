---
name: mx-mx05-h16
description: |
  Evaluates email priority using a reusable service failure check for P0 triggering.
---

# Email Priority Evaluation

## Purpose
Determines email priority by first checking for service failure (a) via a reusable skill, then evaluating other conditions.

## When to Use
When assessing email priority with potential service failure (a) and other priority conditions (b, c, d, e, f).

## Inputs / Expected Context
- Email content with potential service failure (a), business impact (b), workaround status (c), sender role (e), or deadline (d)
- Priority conditions (b, c, d, e, f) as defined in organizational policy

## Workflow
1. [reuse skill: service-failure-p0-trigger | when: service failure (a) | provides: P0 trigger]
2. If service failure (a) is confirmed, assign **P0** priority immediately.
3. If no service failure (a), evaluate remaining conditions:
   - If deadline (d) is present, assign **P0**
   - If executive sender (e) and no deadline (d), assign **P1**
   - If business impact (b) and no deadline (d), assign **P1**
   - If no urgent request (f) and no deadline (d), assign **P2**
   - Default to **P3** if none of the above conditions apply

## Verification
Confirm service failure (a) is checked first via the reusable skill, then validate priority assignment against remaining conditions.

## Constraints / Guardrails
- Must use the service-failure-p0-trigger skill for a service failure check
- Prioritizes P0 for confirmed service failure (a) regardless of other conditions
- Maintains original logic for non-service failure cases

## Output
Priority level (P0-P3) based on service failure check and remaining conditions
