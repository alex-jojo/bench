---
name: MX-mx01-h03
description: |
  Determine email priority using a standardized workflow that incorporates sender role and condition evaluation, with reuse of the email-priority-determination skill for complex cases.
---

# Email Priority Determination (MX-mx01-h03)

## Purpose
Assign email priority using a structured evaluation of sender role and condition triggers, leveraging a reusable priority determination skill.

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
1. Check if sender is an executive (e): 
   - If true → [reuse skill: email-priority-determination | when: sender is executive (e) | provides: priority determination]
2. Else, evaluate conditions a, b, c, d, f using the email-priority-determination skill:
   - [reuse skill: email-priority-determination | when: any of the conditions (a, b, c, d, f) apply | provides: priority determination]

## Verification
- Confirm priority matches sender role (e) override, condition order (a → b → c), and default (P3) when no conditions apply.
- Ensure urgency (f) and deadlines (d) are properly evaluated by the reused skill.

## Constraints / Guardrails
- Executive role (e) always overrides all other conditions.
- Conditions a, b, c must be evaluated in strict order.
- Deadlines (d) and urgent requests (f) are handled by the reused skill.
- The reused skill must be available and correctly configured.

## Output
Priority level: P0, P1, P2, or P3 based on sender role and condition evaluation.
