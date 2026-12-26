---
name: OD-od07-h19
description: |
  Applies "Double points" promotion when conditions c and d are met, using shared condition evaluation logic.
---

# OD-od07-h19 Promotion Rule

## Purpose
Applies the "Double points" promotion when specific conditions are met, using a standardized condition evaluation process.

## When to Use
When an order meets the criteria for "Double points" promotion based on app usage and subtotal.

## Inputs / Expected Context
- Order attributes: app usage (`c`), subtotal ≥ CNY 200 (`d`)
- Reuse of shared condition evaluation logic

## Workflow
1. [reuse skill: Condition-Evaluation-Order | when: conditions a-f are checked | provides: first true condition]
2. If the first true condition in the evaluation sequence is `c` (app) or `d` (subtotal ≥200), apply "Double points" promotion.
3. If no conditions are met, default to "No promotion".

## Verification
- Confirm "Double points" is applied when `c` and `d` are true.
- Validate that the shared evaluation logic correctly prioritizes conditions.

## Constraints / Guardrails
- Relies on accurate condition truth values from input context.
- Cannot override the predefined condition evaluation order.

## Output
Promotion label "Double points" if `c` or `d` is the first true condition; otherwise "No promotion".
