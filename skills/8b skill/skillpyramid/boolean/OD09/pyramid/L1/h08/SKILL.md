---
name: od09-h08
description: |
  Applies "CNY 20 off" promotion when the subtotal meets the CNY 200 threshold and is evaluated before other conditions.
---

# Promotion Selector for Subtotal Threshold

## Purpose
Applies "CNY 20 off" promotion when the subtotal meets the CNY 200 threshold and is evaluated before other conditions.

## When to Use
When determining promotions for orders with a subtotal ≥200 (d), with condition evaluation order prioritizing d over other conditions.

## Inputs / Expected Context
- Three conditions in order: d (subtotal ≥200), c (app placement), f (weekend)
- Default promotion: "No promotion"
- Fact d must be evaluated first in the sequence

## Workflow
1. [reuse skill: condition-order-evaluator | when: evaluating promotion conditions | provides: first true condition result]
   - Conditions: d (subtotal ≥200), c (app placement), f (weekend)
   - Default: "No promotion"
2. Apply the promotion result from the condition-order-evaluator

## Verification
Confirm "CNY 20 off" is selected when d is the first true condition in the ordered evaluation.

## Constraints / Guardrails
- Requires conditions to be evaluated in the specified order (d > c > f)
- Does not handle promotion-to-condition mapping; assumes external rules
- Default only applies if all conditions are false

## Output
Promotion applied based on first true condition (d, c, or f) or default "No promotion"
