---
name: od-od12-h16
description: |
  Apply "CNY 20 off" promotion when the subtotal condition (d) is the first true condition in sequential evaluation.
---

# Apply CNY 20 off Promotion

## Purpose
Trigger the "CNY 20 off" promotion when the subtotal (d) condition is evaluated first in the condition sequence.

## When to Use
When evaluating promotions for orders where the subtotal (d) is the first true condition in the evaluation sequence.

## Inputs / Expected Context
- A set of six facts (a-f) with boolean values.
- A predefined order of conditions to evaluate, with d (subtotal ≥200) prioritized first.

## Workflow
1. [reuse skill: condition-evaluation-in-order | when: conditions are checked in sequence | provides: first true condition result]
2. If the first true condition is d (subtotal ≥200), apply "CNY 20 off".
3. If no conditions are met, default to "No promotion".

## Verification
Confirm that "CNY 20 off" is applied when d is the first true condition in the evaluation order.

## Constraints / Guardrails
- Requires d to be the first condition in the evaluation sequence.
- Does not handle promotions other than "CNY 20 off".

## Output
"CNY 20 off" if d is the first true condition; otherwise, "No promotion".
