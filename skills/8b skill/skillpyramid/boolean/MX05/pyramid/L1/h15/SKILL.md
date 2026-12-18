---
name: mx05-h15-priority-evaluation
description: |
  Evaluates email priority using service failure check and other conditions with explicit reuse of service-failure-p0-trigger
---

# MX05-H15 Priority Evaluation

## Purpose
Determines email priority by first checking for service failure (a) using the service-failure-p0-trigger skill, then evaluating other conditions.

## When to Use
When assessing email priority with potential service failure (a) and other priority factors.

## Inputs / Expected Context
- Email content with potential service failure (a)
- Presence of business impact (b), workaround availability (c), deadlines (d), executive sender (e), and urgent request (f)

## Workflow
1. [reuse skill: service-failure-p0-trigger | when: service failure detected | provides: P0 trigger]
2. If service failure (a) is confirmed, assign P0 priority immediately
3. If no service failure, evaluate remaining conditions:
   - Check (b OR c) AND (d OR e) → P1
   - Check (d) → P2
   - Default to P3 if none apply

## Verification
Confirm service failure check is performed first via the service-failure-p0-trigger skill, then validate against remaining conditions

## Constraints / Guardrails
- Service failure (a) takes precedence over all other conditions
- Must be used after confirming no service failure exists
- Maintains original deadline (d) and executive (e) prioritization logic

## Output
Priority level P0 (if service failure), otherwise P1/P2/P3 based on conditions
