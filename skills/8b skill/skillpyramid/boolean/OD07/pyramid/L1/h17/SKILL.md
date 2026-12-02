---
name: OD-od07-h17
description: |
  Applies "CNY 20 off" promotion when the customer's first order (`a = true`) is the first true condition in the evaluation sequence.
---

# OD-od07-h17: CNY 20 Off Promotion for First Orders

## Purpose
Applies the "CNY 20 off" promotion specifically when the customer's first order (`a = true`) is the first true condition in the evaluation sequence.

## When to Use
When resolving promotions for first-time orders where `a` is the first true condition in the evaluation sequence.

## Inputs / Expected Context
- Condition facts `a` (first order), `b` (membership), `c` (app), `d` (subtotal ≥200), `e` (store-brand), `f` (weekend)
- Evaluation order of conditions (a → b → c → d → e → f)

## Workflow
1. [reuse skill: Condition-Evaluation-Order | when: conditions a-f are evaluated | provides: first true condition]
2. If the first true condition is `a`, apply "CNY 20 off".
3. If the first true condition is any other fact, apply the corresponding promotion from other rules.
4. If all conditions are false, apply "No promotion".

## Verification
- Confirm "CNY 20 off" is applied when `a = true` and no earlier conditions are true.
- Ensure other promotions are applied when different conditions are met.

## Constraints / Guardrails
- Only applies "CNY 20 off" when `a` is the first true condition.
- Cannot override the global evaluation order or condition logic from `Condition-Evaluation-Order`.

## Output
Promotion label: "CNY 20 off" if `a` is the first true condition, otherwise determined by other rules.
