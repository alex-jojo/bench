---
name: MX-mx01-h15
description: |
  Determine email priority based on sender role and condition evaluation, delegating to a standardized priority determination skill.
---

# MX-mx01-h15: Email Priority Determination

## Purpose
Assign email priority using a standardized evaluation of sender role and condition triggers.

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
[reuse skill: email-priority-determination | when: sender is executive (e) | provides: priority determination]
If the sender is an executive (e), the priority is P0. Otherwise, evaluate conditions in order: a (service failure) → P0, b (customer affected) → P1, c (no workaround) → P2. If none apply, default to P3.

## Verification
- Confirm priority matches sender role (e) override, condition order (a → b → c), and default (P3) when no conditions apply.

## Constraints / Guardrails
- Executive role (e) always overrides all other conditions.
- Conditions a, b, c must be evaluated in strict order.
- Deadlines (d) and urgent requests (f) are not part of the priority calculation in this skill.

## Output
Priority level: P0, P1, P2, or P3 based on sender role and condition evaluation.
