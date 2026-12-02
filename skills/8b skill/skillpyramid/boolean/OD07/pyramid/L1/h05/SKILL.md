---
name: OD-od07-h05
description: |
  Determines promotion based on condition evaluation order, defaulting to "No promotion" when all conditions are false.
---

# OD-od07-h05 Promotion Logic

## Purpose
Applies promotions based on condition evaluation order, with "No promotion" as the default when no conditions are met.

## When to Use
When resolving promotions for orders where conditions a (first order), b (membership), and f (weekend) are false, and other conditions are true but not evaluated.

## Inputs / Expected Context
- Condition facts a (first order), b (membership), c (app), d (subtotal ≥200), e (store-brand), f (weekend)
- Evaluation order of conditions (a → b → c → d → e → f)

## Workflow
1. [reuse skill: Condition-Evaluation-Order | when: evaluating promotion conditions | provides: first true condition result]
2. If the result is "No promotion," apply default promotion.
3. If any condition is true, apply the corresponding promotion (e.g., "Double points" for a, "CNY 20 off" for d, etc.).

## Verification
- Confirm "No promotion" is selected when all conditions are false.
- Validate that promotions tied to a, b, or f take precedence over other conditions.

## Constraints / Guardrails
- Relies on strict condition evaluation order enforced by Condition-Evaluation-Order.
- Cannot override condition precedence or modify condition logic.
- Requires accurate tracking of condition truth values.

## Output
Promotion label determined by the first true condition in the evaluation sequence, or "No promotion" as default.
