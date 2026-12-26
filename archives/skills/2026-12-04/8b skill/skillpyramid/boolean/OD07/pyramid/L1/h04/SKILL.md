---
name: OD-od07-h04
description: |
  Applies "CNY 20 off" promotion when store-brand item (e) is the first true condition in the evaluation sequence, using shared condition evaluation logic.
---

# CNY 20 off Promotion for Store-Brand Items

## Purpose
Applies the "CNY 20 off" promotion when a store-brand item is the first true condition in the evaluation sequence.

## When to Use
When an order includes a store-brand item (fact e) and this condition is evaluated before others, triggering the "CNY 20 off" promotion.

## Inputs / Expected Context
- Condition facts a (first order), b (membership), c (app), d (subtotal ≥200), e (store-brand), f (weekend)
- Evaluation order of conditions (a → b → c → d → e → f)

## Workflow
1. [reuse skill: Condition-Evaluation-Order | when: conditions are checked | provides: first true condition]
2. If the first true condition is e (store-brand item), apply "CNY 20 off" promotion.
3. If no conditions are true, apply default "No promotion".

## Verification
- Confirm "CNY 20 off" is applied when e is the first true condition.
- Validate default behavior when all conditions are false.

## Constraints / Guardrails
- Relies on Condition-Evaluation-Order for strict condition precedence.
- Cannot modify condition evaluation order or logic.
- Requires accurate tracking of condition truth values.

## Output
Promotion label "CNY 20 off" if e is the first true condition, otherwise "No promotion".
