---
name: od-od11-h06
description: |
  Applies "Double points" promotion when the first order condition (a) is the first true condition in sequential evaluation
---

# Promotion for First Order

## Purpose
Applies the "Double points" promotion when the customer's order is their first order, leveraging shared condition evaluation logic.

## When to Use
When determining promotions for orders where the first order condition (a) is the first true condition in the evaluation sequence.

## Inputs / Expected Context
- Conditions a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (Saturday)
- Shared condition evaluation logic from `condition-evaluation-logic`

## Workflow
1. [reuse skill: condition-evaluation-logic | when: conditions a-f are evaluated | provides: promotion based on first true condition]
2. If the first true condition is `a` (first order), return "Double points"
3. If no conditions are met, default to "No promotion"

## Verification
Confirm that "Double points" is applied when `a` is true and no other conditions are met. Validate default behavior when all conditions are false.

## Constraints / Guardrails
- Must use the shared condition evaluation logic as the foundation
- Only applies "Double points" when `a` is the first true condition
- Preserves the evaluation order and default fallback from the shared logic

## Output
"Double points" if `a` is the first true condition, otherwise the result from the shared condition evaluation logic
