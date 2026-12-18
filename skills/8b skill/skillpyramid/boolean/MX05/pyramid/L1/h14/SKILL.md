---
name: mx-mx05-h14
description: |
  Determines email priority with service failure override for P0
---

# Email Priority Evaluation with Service Failure Check

## Purpose
Evaluates email priority considering service failure as a P0 trigger, with deadline/executive/urgent conditions for P2.

## When to Use
When assessing email priority with potential service failure (a), deadline (d), executive sender (e), or urgent request (f).

## Inputs / Expected Context
- Email content with potential service failure (a), deadline (d), executive sender (e), or urgent request (f)

## Workflow
1. [reuse skill: service-failure-p0-trigger | when: service failure (a) | provides: P0 priority]
2. If service failure detected, assign P0 priority
3. Else, check if deadline (d) OR executive sender (e) OR urgent request (f) - assign P2
4. Else, default to P3

## Verification
Confirm service failure check precedes other conditions, and priority aligns with:
- P0 for service failure
- P2 for deadline/executive/urgent
- P3 otherwise

## Constraints / Guardrails
- Service failure (a) takes precedence over all other conditions
- Only applies to emails with explicit service failure reports
- Maintains original deadline/executive/urgent logic for P2

## Output
Priority level P0 (service failure), P2 (deadline/executive/urgent), or P3 (default)
