---
name: od-od09-h06
description: |
  Applies "Double points" promotion when conditions c (app) and e (store-brand item) are both true
---

# Double Points Promotion

## Purpose
Applies the "Double points" promotion when an order is placed via the app and includes a store-brand item.

## When to Use
When evaluating promotions for orders that meet both conditions c (app) and e (store-brand item).

## Inputs / Expected Context
- Conditions a-f (first order, membership, app, subtotal ≥200, store-brand item, Saturday/Sunday)
- Promotion mappings (e.g., "Double points" for specific condition combinations)

## Workflow
[reuse skill: condition-evaluation-sequence | when: conditions a-f are checked sequentially | provides: first-true-condition promotion logic]
1. Evaluate conditions a-f in sequence using the condition-evaluation-sequence skill.
2. If the evaluation result is "Double points", apply it.
3. Else, apply default "No promotion".

## Verification
Confirm the promotion is "Double points" when both c and e are true, and "No promotion" otherwise.

## Constraints / Guardrails
- Requires conditions c and e to be explicitly checked in combination.
- Does not apply if conditions a-f are met in a different order.

## Output
The promotion applied based on the evaluation of conditions c and e.
