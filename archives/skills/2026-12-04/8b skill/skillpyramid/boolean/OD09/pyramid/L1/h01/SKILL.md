---
name: od-od09-h01
description: |
  Determines promotion for orders with store-brand item (e), app placement (c), subtotal ≥ CNY 200 (d), and Saturday (f) using shared condition evaluation logic
---

# Order Promotion Evaluation

## Purpose
Applies the correct promotion based on sequential condition checks using shared evaluation logic for specific order characteristics.

## When to Use
When evaluating promotions for orders containing a store-brand item, placed via app, with subtotal ≥ CNY 200, and on Saturday.

## Inputs / Expected Context
- Conditions a-f (first order, membership, app, subtotal ≥200, store-brand item, Saturday/Sunday)
- Promotion mappings (e.g., a → Double points, c AND d → CNY 20 off)
- Feedback about submitted labels

## Workflow
[reuse skill: condition-evaluation-sequence | when: conditions a-f are checked sequentially | provides: first-true-condition promotion logic]
Pass conditions e (store-brand item), c (app), d (subtotal ≥200), and f (Saturday) to the shared condition evaluation sequence. The sequence will check conditions in order and return the first true condition's promotion.

## Verification
Confirm the promotion matches the first true condition in the evaluation sequence. Validate that conditions are checked in the specified order and that the correct label is selected based on feedback.

## Constraints / Guardrails
- Must use the exact condition evaluation order from the shared skill
- Cannot override the shared skill's logic
- Feedback about incorrect labels must be respected

## Output
The promotion applied based on the first true condition in the evaluation sequence, considering the instance's specific conditions (e, c, d, f)
