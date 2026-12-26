---
name: od-od07-h01
description: |
  Applies "CNY 20 off" promotion when condition evaluation logic identifies it as the first true condition.
---

# CNY 20 off Promotion

## Purpose
Applies the "CNY 20 off" promotion when condition evaluation logic identifies it as the first true condition in the ordered sequence.

## When to Use
When the condition evaluation order determines "CNY 20 off" is the first applicable promotion.

## Inputs / Expected Context
- Condition facts a (first order), b (membership), c (app), d (subtotal ≥200), e (store-brand), f (weekend)
- Reuse of condition evaluation logic from Condition-Evaluation-Order

## Workflow
1. [reuse skill: Condition-Evaluation-Order | when: conditions a-f are evaluated | provides: first true condition]
2. If the first true condition is c (app usage), apply "CNY 20 off" promotion.
3. If no conditions are true, default to "No promotion".

## Verification
- Confirm "CNY 20 off" is applied when condition evaluation order selects c as the first true condition.
- Validate "No promotion" is selected when all conditions are false.

## Constraints / Guardrails
- Relies on strict condition evaluation order from Condition-Evaluation-Order.
- Cannot override condition precedence or modify condition logic.
- Requires accurate tracking of condition truth values.

## Output
Promotion label "CNY 20 off" if condition evaluation selects it; otherwise "No promotion"
