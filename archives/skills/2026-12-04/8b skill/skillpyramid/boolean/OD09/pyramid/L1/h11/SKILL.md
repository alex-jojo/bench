---
name: od-od09-h11
description: |
  Applies "Double points" promotion when conditions b (membership) and d (subtotal ≥200) are true
---

# Double Points Promotion

## Purpose
Applies the "Double points" promotion when conditions b (membership) and d (subtotal ≥ CNY 200) are true.

## When to Use
When evaluating promotions for orders that meet both membership status (b) and subtotal ≥ CNY 200 (d).

## Inputs / Expected Context
- Customer membership status (b)
- Merchandise subtotal before discounts (d)
- Promotion mappings (e.g., b AND d → Double points)

## Workflow
[reuse skill: condition-evaluation-sequence | when: a-f conditions are checked sequentially | provides: first-true-condition promotion logic]
1. Determine the promotion result from the condition-evaluation-sequence.
2. Apply the promotion result.

## Verification
Confirm "Double points" is applied when both b and d are true. Validate that other conditions (a, c, e, f) are false in this scenario.

## Constraints / Guardrails
- Only applies when b and d are explicitly true.
- Does not override promotions from other conditions that may be true.

## Output
The promotion applied based on the first true condition in the evaluation sequence.
