---
name: od-od09-h14
description: |
  Applies "CNY 20 off" promotion when fact d (subtotal ≥200) is the first true condition in the evaluation sequence.
---

# Promotion Decision for Subtotal ≥200

## Purpose
Applies "CNY 20 off" promotion when fact d (subtotal ≥200) is the first true condition in the evaluation sequence.

## When to Use
When evaluating promotions where fact d takes precedence over other conditions (e.g., e, f).

## Inputs / Expected Context
- Three ordered conditions: [d, e, f]
- Default promotion: "No promotion"
- Fact d (subtotal ≥200) is the highest priority condition

## Workflow
1. [reuse skill: condition-order-evaluator | when: evaluating promotion conditions | provides: first true condition result]
2. If the first true condition is d, apply "CNY 20 off"
3. If no conditions are true, apply default "No promotion"

## Verification
Confirm "CNY 20 off" is applied when fact d is the first true condition, with default used otherwise.

## Constraints / Guardrails
- Requires conditions to be ordered as [d, e, f]
- Only applies "CNY 20 off" for fact d; other conditions do not trigger promotions
- Fact d must be explicitly checked first

## Output
The promotion applied based on the first true condition or the default
