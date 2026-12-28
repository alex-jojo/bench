---
name: MX-mx01-h14
description: |
  Determine email priority using a standardized evaluation of sender role and condition status, delegating to a reusable priority determination skill.
---

# Email Priority Determination (MX-mx01-h14)

## Purpose
Assign email priority based on sender role and condition evaluation, leveraging a reusable priority determination skill.

## When to Use
- When determining email urgency based on sender role (e) and condition status (a, b, c, d, f).

## Inputs / Expected Context
- Sender role (e): boolean (true if executive)
- Condition a: service failure (boolean)
- Condition b: customer affected (boolean)
- Condition c: no workaround (boolean)
- Condition d: deadline (boolean)
- Condition f: urgent request (boolean)

## Workflow
[reuse skill: email-priority-determination | when: sender role (e) or conditions (a, b, c) apply | provides: priority level determination]

## Verification
- Confirm priority matches sender role (e) override, condition order (a → b → c), and default (P3) when no conditions apply.

## Constraints / Guardrails
- Executive role (e) always overrides all other conditions.
- Conditions a, b, c must be evaluated in strict order.
- Deadlines (d) and urgent requests (f) are not part of the priority calculation in this skill.

## Output
Priority level: P0, P1, P2, or P3 based on sender role and condition evaluation.
