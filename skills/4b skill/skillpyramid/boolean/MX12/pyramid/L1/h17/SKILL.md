---
name: MX-mx12-h17
description: |
  Evaluates email priority based on predefined conditions using a reusable priority determination skill.
---

# MX-mx12-h17: Email Priority Evaluation

## Purpose
Assess email urgency by delegating to a standardized priority determination skill, ensuring consistent application of priority rules.

## When to Use
- Emails with deadlines, service failures, or business impacts
- Scenarios requiring standardized priority assignment

## Inputs / Expected Context
- a: Service failure flag (true/false)
- b: Customer business impact (true/false)
- c: No workaround available (true/false)
- d: Deadline specified (true/false)
- e: Sender is executive (true/false)
- f: Urgent action requested (true/false)

## Workflow
[reuse skill: determine-email-priority | when: a, b, c, d, e, f | provides: priority level]
The email's priority is determined by the first true condition among service failure, customer impact with no workaround, or deadline with executive urgency. Defaults to P3 if none apply.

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
