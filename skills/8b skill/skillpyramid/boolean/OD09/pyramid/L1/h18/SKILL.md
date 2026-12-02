---
name: od-od09-h18
description: |
  Applies "CNY 20 off" promotion when conditions c (app) or d (subtotal ≥200) are met via sequential evaluation
---

# Promotion Application for CNY 20 off

## Purpose
Applies the "CNY 20 off" promotion when specific conditions are met through a standardized sequential evaluation process.

## When to Use
When determining promotions based on sequential condition checks (a-f) with the first true condition determining the outcome, specifically for "CNY 20 off" promotions.

## Inputs / Expected Context
- Conditions a-f (first order, membership, app, subtotal ≥200, store-brand item, Saturday/Sunday)
- Promotion mappings (e.g., c OR d → CNY 20 off)

## Workflow
[reuse skill: condition-evaluation-sequence | when: conditions a-f are checked sequentially | provides: first-true-condition promotion logic]
If the evaluation sequence identifies condition c (app) or d (subtotal ≥200) as the first true condition, apply "CNY 20 off". Other conditions are evaluated in sequence per the shared logic.

## Verification
Confirm the promotion is "CNY 20 off" when condition c or d is the first true condition in the evaluation sequence, and no earlier conditions override this result.

## Constraints / Guardrails
- Relies on the condition-evaluation-sequence skill for correct condition ordering
- Only applies "CNY 20 off" when conditions c or d are the first true condition
- Does not handle promotions other than "CNY 20 off"

## Output
"CNY 20 off" promotion when conditions c (app) or d (subtotal ≥200) are the first true condition in the sequential evaluation
