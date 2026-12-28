---
name: MX-mx01-h20
description: |
  Determine email priority using a shared priority determination skill.
---

# Email Priority Determination (Revised)

## Purpose
Assign email priority using a standardized, reusable skill for condition evaluation.

## When to Use
- When determining email urgency based on sender role (e) and condition status (a, b, c).

## Inputs / Expected Context
- Sender role (e): boolean (true if executive)
- Condition a: service failure (boolean)
- Condition b: customer affected (boolean)
- Condition c: no workaround (boolean)

## Workflow
1. [reuse skill: email-priority-determination | when: sender is executive (e) | provides: priority determination based on e, a, b, c]
2. If sender is not an executive (e):
   - Check condition a (service failure): true → P0
   - Check condition b (customer affected): true → P1
   - Check condition c (no workaround): true → P2
3. If none of a, b, c are true → return P3

## Verification
- Confirm priority matches sender role (e) override, condition order (a → b → c), and default (P3) when no conditions apply.

## Constraints / Guardrails
- Executive role (e) always overrides all other conditions.
- Conditions a, b, c must be evaluated in strict order.
- Deadlines (d) and urgent requests (f) are not part of the priority calculation in this skill.

## Output
Priority level: P0, P1, P2, or P3 based on sender role and condition evaluation.
