---
name: MX-mx12-h05
description: |
  Evaluates email priority using a standardized logic block for condition-based prioritization.
---

# MX-mx12-h05

## Purpose
Assess email urgency by delegating to a standardized priority evaluation system that checks conditions in order.

## When to Use
- Emails requiring structured priority determination
- Service failure reports
- Deadline and executive sender scenarios

## Inputs / Expected Context
- a: Service failure flag (true/false)
- b: Customer business impact (true/false)
- c: No workaround available (true/false)
- d: Deadline specified (true/false)
- e: Sender is executive (true/false)
- f: Urgent action requested (true/false)

## Workflow
[reuse skill: determine-email-priority | when: a, d, e, f | provides: priority evaluation]
1. Delegates to the standardized priority evaluation system
2. System checks conditions in order: a → b/c → d/e/f → default
3. Returns priority level (P0-P3) based on first true condition

## Verification
- Confirm conditions are passed to the evaluation system
- Validate priority matches the first true condition
- Ensure default applies when no conditions are met

## Constraints / Guardrails
- Conditions must be checked in the specified order
- Deadline (d) and executive (e) must both be true for condition 3
- Urgent request (f) alone does not override other conditions
- Default applies only when all conditions are false

## Output
Priority level (P0, P1, P2, or P3) based on first true condition
