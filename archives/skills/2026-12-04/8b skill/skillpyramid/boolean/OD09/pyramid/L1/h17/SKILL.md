---
name: od-od09-h17
description: |
  Determines promotion based on sequential condition evaluation using a shared atomic skill
---

# Promotion Decision with Condition Evaluation

## Purpose
Applies the correct promotion by leveraging a shared condition evaluation workflow to determine the first true condition among a-f.

## When to Use
When evaluating promotions based on sequential condition checks (a-f) with the first true condition determining the outcome.

## Inputs / Expected Context
- Conditions a-f (first order, membership, app, subtotal ≥200, store-brand item, Saturday/Sunday)
- Promotion mappings (e.g., a → Double points, c AND d → CNY 20 off)

## Workflow
1. [reuse skill: condition-evaluation-sequence | when: conditions a-f are checked in order | provides: first true condition's promotion]
2. Use the result from the shared condition evaluation to determine the promotion.

## Verification
Confirm the promotion matches the first true condition in the evaluation sequence. Validate that conditions are checked in the specified order.

## Constraints / Guardrails
- Conditions must be evaluated in the exact order a-f.
- Each condition must be a single fact or combination of facts using AND/OR.
- The default ("No promotion") applies only if all conditions are false.

## Output
The promotion applied based on the first true condition in the evaluation sequence.
