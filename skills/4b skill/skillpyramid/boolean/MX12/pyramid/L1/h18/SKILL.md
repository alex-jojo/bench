---
name: MX-mx12-h18
description: |
  Determines email priority by delegating to a shared logic skill for condition-based evaluation.
---

# MX-mx12-h18

## Purpose
Delegates email priority determination to a shared logic skill that evaluates conditions in order.

## When to Use
- Emails requiring urgent action evaluation
- Service failure reports
- Customer business impact assessments
- Deadline and executive sender scenarios

## Inputs / Expected Context
- a: Service failure flag (true/false)
- b: Customer business impact (true/false)
- c: No workaround available (true/false)
- d: Deadline specified (true/false)
- e: Sender is executive (true/false)
- f: Urgent action requested (true/false)

## Workflow
[reuse skill: determine-email-priority | when: a, b, c, d, e, f | provides: priority level]
Assign the priority level returned by the shared skill to the email.

## Verification
- Confirm the shared skill's conditions are evaluated in strict order
- Validate priority matches the first true condition
- Ensure default applies when no conditions are met

## Constraints / Guardrails
- Conditions must be checked in the specified order
- Deadline (d) and executive (e) must both be true for condition 3
- Urgent request (f) alone does not override other conditions
- Default applies only when all conditions are false

## Output
Priority level (P0, P1, P2, or P3) based on first true condition
