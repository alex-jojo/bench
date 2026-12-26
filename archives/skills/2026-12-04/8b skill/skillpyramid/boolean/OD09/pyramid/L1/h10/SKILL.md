---
name: od-od09-h10
description: |
  Applies "Double points" promotion when condition c is the first true condition in the evaluation sequence
---

## Purpose
Applies the "Double points" promotion when the order was placed through the app (condition c) and it is the first true condition in the evaluation sequence.

## When to Use
When the order was placed through the app (condition c) and it is the first true condition evaluated, triggering the "Double points" promotion.

## Inputs / Expected Context
- Conditions a-f (first order, membership, app, subtotal ≥200, store-brand item, Saturday/Sunday)
- Promotion mappings (e.g., c → Double points)

## Workflow
[reuse skill: condition-evaluation-sequence | when: conditions a-f are checked sequentially | provides: first-true-condition promotion logic]
1. Confirm the promotion is "Double points" when condition c is the first true condition in the evaluation sequence.

## Verification
Confirm that the promotion is "Double points" when condition c is the first true condition in the evaluation sequence.

## Constraints / Guardrails
- Conditions must be evaluated in the exact order a-f.
- The promotion "Double points" is applied only if condition c is the first true condition.

## Output
The promotion applied based on the first true condition in the evaluation sequence, which is "Double points" when condition c is met first.
