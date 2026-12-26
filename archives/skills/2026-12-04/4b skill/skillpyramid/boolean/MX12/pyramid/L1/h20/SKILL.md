---
name: MX-mx12-h20
description: |
  Evaluates email priority based on predefined conditions using a shared logic skill.
---

# MX-mx12-h20

## Purpose
Determines email priority by delegating to a shared logic skill that evaluates conditions in order.

## When to Use
- Emails with deadlines, urgent requests, or customer impact
- Scenarios requiring structured priority assignment

## Inputs / Expected Context
- a: Service failure flag (true/false)
- b: Customer business impact (true/false)
- c: No workaround available (true/false)
- d: Deadline specified (true/false)
- e: Sender is executive (true/false)
- f: Urgent action requested (true/false)

## Workflow
[reuse skill: determine-email-priority | when: a, b, c, d, e, f | provides: priority level]

## Verification
- Confirm the shared skill correctly evaluates conditions in order
- Validate priority matches the first true condition
- Ensure default applies when no conditions are met

## Constraints / Guardrails
- Conditions must be evaluated in the specified order
- Deadline (d) and executive (e) must both be true for condition 3
- Urgent request (f) alone does not override other conditions
- Default applies only when all conditions are false

## Output
Priority level (P0, P1, P2, or P3) based on first true condition
