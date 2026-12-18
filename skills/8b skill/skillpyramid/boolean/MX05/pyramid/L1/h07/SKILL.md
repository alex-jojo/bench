---
name: mx-mx05-h07
description: |
  Evaluates email priority with service failure check as primary condition using a shared atomic skill.
---

# MX-MX05-H07 Priority Evaluation

## Purpose
Determines email priority by first checking for service failure (a) via a dedicated skill, then evaluating deadlines and urgency.

## When to Use
When assessing email priority with potential service failure (a), deadlines (d), or urgent requests (f).

## Inputs / Expected Context
- Email content with potential service failure (a), deadlines (d), or urgent requests (f)

## Workflow
1. [reuse skill: service-failure-p0-trigger | when: service failure detected | provides: P0 confirmation]
2. If service failure confirmed, assign P0 and exit.
3. Else, check if email states a deadline (d). If true, assign P1.
4. Else, evaluate if customer business is affected (b) or no workaround exists (c). If true, assign P1.
5. Else, check if sender is executive (e) or explicit urgent request (f). If true, assign P1.
6. Default to P3 if none of the above conditions are met.

## Verification
Confirm service failure check is performed first via the shared skill, then other conditions are evaluated in priority order.

## Constraints / Guardrails
- Service failure check must precede all other conditions.
- Deadline (d) takes precedence over urgency (f) when both are present.
- Only applies to emails with explicit service failure, deadlines, or urgent requests.

## Output
Priority level P0, P1, or P3 based on condition evaluation
