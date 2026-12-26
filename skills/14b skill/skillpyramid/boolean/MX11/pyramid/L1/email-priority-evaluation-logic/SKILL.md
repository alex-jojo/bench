---
name: email-priority-evaluation-logic
description: |
  Evaluate email priority by checking conditions in order: (1) service failure + business impact + no workaround → P0; (2) deadline + executive OR urgent request → P1; (3) urgent request → P2; default to P3. Conditions are evaluated sequentially with the first true condition determining the priority.
---

# Email Priority Evaluation Logic

## Purpose
Determine the priority level (P0-P3) for an email based on predefined conditions in a specific order of evaluation.

## When to Use
When assessing the urgency of an email requiring service intervention, especially in customer support or incident management contexts.

## Inputs / Expected Context
- Email content with observable facts: service failure (a), business impact (b), workaround availability (c), deadline (d), executive sender (e), urgent request (f)

## Workflow
1. Check if all of (a, b, c) are true → assign P0
2. If not, check if (d AND e) OR (d AND f) is true → assign P1
3. If not, check if f is true → assign P2
4. If none apply, default to P3

## Verification
Confirm that the first applicable condition in the sequence was used to determine the priority level.

## Constraints / Guardrails
- Conditions must be evaluated in strict sequence
- No condition can override a previously evaluated true condition
- Executive sender (e) status only affects condition 2 and 3
- Deadline (d) alone does not justify higher priority without additional factors

## Output
Priority level (P0-P3) assigned based on the first matching condition in the evaluation sequence.
