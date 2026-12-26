---
name: od07-h09
description: |
  Applies "CNY 20 off" promotion when the first true condition in the evaluation sequence is membership (b) or app placement (c).
---

# OD-od07-h09 Promotion Rule

## Purpose
Applies the "CNY 20 off" promotion when the first true condition in the evaluation sequence is either membership (b) or app placement (c).

## When to Use
When evaluating promotions for orders where the first true condition in the evaluation sequence is membership (b) or app placement (c).

## Inputs / Expected Context
- Condition facts a (first order), b (membership), c (app), d (subtotal ≥200), e (store-brand), f (weekend)
- Evaluation order of conditions (a → b → c → d → e → f)

## Workflow
1. [reuse skill: Condition-Evaluation-Order | when: conditions a-f are evaluated | provides: promotion label]
2. If the evaluation result is "CNY 20 off", apply the promotion.
3. Otherwise, use the default "No promotion".

## Verification
- Confirm "CNY 20 off" is applied when the first true condition is b or c.
- Ensure default behavior when conditions do not match.

## Constraints / Guardrails
- Depends on accurate condition evaluation order.
- Cannot override the shared condition evaluation logic.

## Output
Promotion label "CNY 20 off" when the first true condition is b or c; otherwise "No promotion".
