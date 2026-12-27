---
name: EmailPriorityEvaluator
description: |
  Evaluates email priority based on a sequence of conditions, assigning the first true condition's priority or default.
---

# Email Priority Evaluator

## Purpose
Determine the priority of an email by sequentially checking predefined conditions. The priority is assigned based on the first true condition, with a default priority if none are met.

## When to Use
- When evaluating email urgency based on service failure, customer impact, workaround availability, deadlines, executive involvement, or urgent requests.

## Inputs / Expected Context
- Email content containing conditions (a, b, c, d, e, f).
- Sender's role (executive or not).
- Presence of deadlines or urgent requests.

## Workflow
1. **Check condition a (service failure)**: If true, assign **P0**.
2. **Else, check condition c (no workaround)**: If true, assign **P2**.
3. **Else, check condition b (customer affected)**: If true, assign **P1**.
4. **Else, check condition d (deadline)**: If true, assign **P0**.
5. **Else, check condition e (executive sender)**: If true, assign **P2**.
6. **Else, check condition f (urgent request)**: If true, assign **P0**.
7. **Default**: Assign **P3**.

## Verification
- Confirm conditions are evaluated in the specified order.
- Ensure priority is assigned based on the first true condition.
- Validate default priority (P3) is applied when no conditions are met.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order (a → c → b → d → e → f).
- Priority is determined by the first true condition, not subsequent ones.
- Default (P3) applies only when all conditions are false.

## Output
The priority level (P0, P1, P2, or P3) assigned to the email based on the evaluated conditions.
