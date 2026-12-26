---
name: MX-mx12-h11
description: |
  Assigns email priority based on the first true condition among service failure, customer impact with no workaround, or deadline with executive urgency. Defaults to P3 if none apply.
---

# MX-mx12-h11

## Purpose
Determines email priority by evaluating conditions through the determine-email-priority skill.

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

## Verification
- Confirm conditions are evaluated in strict order
- Validate priority matches the first true condition
- Ensure default applies when no conditions are met

## Constraints / Guardrails
- Conditions must be checked in the specified order
- Deadline (d) and executive (e) must both be true for condition 3
- Urgent request (f) alone does not override other conditions
- Default applies only when all conditions are false

## Output
Priority level (P0, P1, P2, or P3) based on first true condition
