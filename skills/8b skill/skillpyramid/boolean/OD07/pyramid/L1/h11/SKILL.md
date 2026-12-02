---
name: OD-od07-h11
description: |
  Applies **Double points** promotion when membership (b) and weekend (f) conditions are met through condition evaluation order.
---

# Double Points Promotion

## Purpose
Applies the Double points promotion when membership status and weekend ordering conditions are met, following the condition evaluation sequence.

## When to Use
When a customer is a member (b) and places an order on Saturday/Sunday (f), triggering the Double points promotion.

## Inputs / Expected Context
- Condition facts a (first order), b (membership), c (app), d (subtotal ≥200), e (store-brand), f (weekend)
- Evaluation order of conditions (a → b → c → d → e → f)

## Workflow
1. [reuse skill: Condition-Evaluation-Order | when: conditions a-f are checked in sequence | provides: first true condition]
2. If the first true condition is b (membership) AND f (weekend), apply **Double points** promotion.
3. If no conditions are met, apply default "No promotion".

## Verification
- Confirm Double points is selected when both b and f are true.
- Validate "No promotion" is selected when all conditions are false.

## Constraints / Guardrails
- Relies on Condition-Evaluation-Order for condition precedence.
- Cannot override the evaluation sequence or condition logic.
- Requires accurate tracking of condition truth values.

## Output
Promotion label "Double points" when b AND f are first true conditions, otherwise "No promotion".
