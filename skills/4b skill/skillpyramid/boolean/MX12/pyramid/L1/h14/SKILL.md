---
name: MX-mx12-h14
description: |
  Determines email priority using shared condition evaluation logic.
---

# MX-mx12-h14

## Purpose
Assigns an email priority (P0-P3) by evaluating predefined conditions in order, delegating to a shared priority determination skill.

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
The email's priority is determined by the first true condition among:
1. Service failure (a = true) → P0
2. Customer impact + no workaround (b AND c) OR deadline (d) → P1
3. Executive sender (e = true) AND urgent action requested (f = true) → P0
Default: P3 if none apply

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
