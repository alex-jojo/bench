---
name: od-od09-h05
description: |
  Applies "Double points" promotion when condition a (first order) is the first true condition in the evaluation sequence.
---

# Double Points Promotion

## Purpose
Applies the "Double points" promotion when condition a (first order) is the first true condition in the sequential evaluation of a-f.

## When to Use
When evaluating promotions for orders where condition a (first order) is the first true condition in the a-f sequence.

## Inputs / Expected Context
- Conditions a-f (first order, membership, app, subtotal ≥200, store-brand item, Saturday/Sunday)
- Promotion mappings (e.g., a → Double points)

## Workflow
[reuse skill: condition-evaluation-sequence | when: conditions a-f are checked sequentially | provides: first-true-condition promotion logic]
If the first true condition among a-f is a (first order), apply "Double points". This is confirmed by the instance where a, b, and c were true, and the feedback ruled out "No promotion".

## Verification
Confirm the promotion is "Double points" when condition a is the first true condition in the evaluation sequence. Validate that the evaluation sequence correctly prioritizes a over other conditions.

## Constraints / Guardrails
- Conditions must be evaluated in the exact order a-f.
- This skill only applies when condition a is the first true condition in the sequence.

## Output
"Double points" promotion when condition a (first order) is the first true condition in the evaluation sequence.
