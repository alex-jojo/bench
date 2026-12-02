---
name: condition-evaluation-sequence
description: |
  Evaluates conditions a-f in order, applying the first true condition's promotion
---

# Condition Evaluation Sequence

## Purpose
Determines the applicable promotion by sequentially checking conditions a-f and applying the first true condition's associated promotion.

## When to Use
When evaluating promotions based on sequential condition checks (a-f) with the first true condition determining the outcome.

## Inputs / Expected Context
- Conditions a-f (first order, membership, app, subtotal ≥200, store-brand item, Saturday/Sunday)
- Promotion mappings (e.g., a → Double points, c AND d → CNY 20 off)

## Workflow
[reuse skill: condition-evaluation-sequence | when: conditions a-f are checked sequentially | provides: first-true-condition promotion logic]
1. Check condition a (first order). If true, apply its promotion.
2. If a is false, check condition b (membership). If true, apply its promotion.
3. If b is false, check condition c (app). If true, apply its promotion.
4. If c is false, check condition d (subtotal ≥200). If true, apply its promotion.
5. If d is false, check condition e (store-brand item). If true, apply its promotion.
6. If e is false, check condition f (Saturday/Sunday). If true, apply its promotion.
7. If all conditions are false, apply the default promotion ("No promotion").

## Verification
Confirm the promotion matches the first true condition in the evaluation sequence. Validate that conditions are checked in the specified order.

## Constraints / Guardrails
- Conditions must be evaluated in the exact order a-f.
- Each condition must be a single fact or combination of facts using AND/OR.
- The default ("No promotion") applies only if all conditions are false.

## Output
The promotion applied based on the first true condition in the evaluation sequence.
