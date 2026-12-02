---
name: MX-mx12-h16
description: |
  Evaluates email priority based on predefined conditions using a shared logic skill.
---

# MX-mx12-h16

## Purpose
Determine email priority by evaluating conditions through a reusable priority assessment skill.

## When to Use
- Emails with customer business impact but available workarounds
- Emails from executives without urgent action requests
- Cases where deadline and executive status do not apply

## Inputs / Expected Context
- a: Service failure flag (true/false)
- b: Customer business impact (true/false)
- c: No workaround available (true/false)
- d: Deadline specified (true/false)
- e: Sender is executive (true/false)
- f: Urgent action requested (true/false)

## Workflow
[reuse skill: determine-email-priority | when: a, b, c, d, e, f | provides: priority level]
The priority is calculated by evaluating the first true condition among service failure, customer impact with no workaround, or deadline with executive urgency. If none apply, the default priority is P3.

## Verification
- Confirm the reuse reference correctly delegates to determine-email-priority
- Validate priority calculation follows the first true condition rule
- Ensure default applies when no conditions are met

## Constraints / Guardrails
- Conditions must be evaluated in the specified order
- Deadline (d) and executive (e) must both be true for condition 3
- Urgent request (f) alone does not override other conditions
- Default applies only when all conditions are false

## Output
Priority level (P0, P1, P2, or P3) based on first true condition
