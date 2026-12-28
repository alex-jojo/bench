---
name: MX-mx01-h10
description: |
  Determine email priority based on sender role and condition evaluation.
---

# Email Priority Determination

## Purpose
Assign email priority using a structured evaluation of sender role and condition triggers.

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
1. [reuse skill: email-priority-determination | when: sender role (e) or conditions (a, b, c, d, f) | provides: priority level]
2. The email's priority is determined by the first true condition in the order of a, b, c, with the default being P3. Executive sender (e) overrides the default to P0.

## Verification
- Confirm priority matches sender role (e) override, condition order (a → b → c), and default (P3) when no conditions apply.

## Constraints / Guardrails
- Executive role (e) always overrides all other conditions.
- Conditions a, b, c must be evaluated in strict order.
- Deadlines (d) and urgent requests (f) are not part of the priority calculation in this skill.

## Output
Priority level: P0, P1, P2, or P3 based on sender role and condition evaluation.
