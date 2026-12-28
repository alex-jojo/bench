---
name: MX-mx01-h11
description: |
  Determine email priority based on sender role and condition evaluation, delegating to a standardized priority determination skill.
---

# Email Priority Determination (MX-mx01-h11)

## Purpose
Assign email priority using a structured evaluation of sender role and condition status, delegating to a canonical priority determination skill.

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
1. [reuse skill: email-priority-determination | when: sender is executive (e) | provides: priority determination]
2. If sender is not an executive (e is false):
   a. Evaluate conditions in order:
      - a (service failure): true → P0
      - b (customer affected): true → P1
      - c (no workaround): true → P2
   b. If none of a, b, c are true → return P3

## Verification
- Confirm priority matches sender role (e) override, condition order (a → b → c), and default (P3) when no conditions apply.
- Validate that the reuse reference correctly delegates to the standardized priority determination skill.

## Constraints / Guardrails
- Executive role (e) always overrides all other conditions.
- Conditions a, b, c must be evaluated in strict order.
- Deadlines (d) and urgent requests (f) are not part of the priority calculation in this skill.
- The reuse reference ensures consistent priority assignment across similar emails.

## Output
Priority level: P0, P1, P2, or P3 based on sender role and condition evaluation.
