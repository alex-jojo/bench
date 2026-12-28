---
name: MX-mx01-h13
description: |
  Determine email priority using standardized conditions and executive override.
---

# Email Priority Determination

## Purpose
Assign email priority based on sender role and condition evaluation using a standardized, reusable method.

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
1. [reuse skill: email-priority-determination | when: sender is executive (e) or conditions a, b, c, d, f | provides: priority determination]
   - This skill handles all priority logic: executive override (e → P0), condition order (a → b → c), and default (P3).
2. If the reuse skill returns a priority, apply it directly.

## Verification
- Confirm priority matches sender role (e) override, condition order (a → b → c), and default (P3) when no conditions apply.

## Constraints / Guardrails
- Executive role (e) always overrides all other conditions.
- Conditions a, b, c must be evaluated in strict order.
- Deadlines (d) and urgent requests (f) are not part of the priority calculation in this skill.
- Reuse skill must be available and correctly configured.

## Output
Priority level: P0, P1, P2, or P3 based on sender role and condition evaluation.
