---
name: od-od04-h02
description: |
  Determines promotion based on condition priority, delegating subtotal threshold evaluation to a specialized skill
---

# Promotion Condition Evaluation

## Purpose
Applies the correct promotion by evaluating conditions in priority order, delegating subtotal threshold checks to a dedicated skill.

## When to Use
When determining promotions based on order conditions with prioritized evaluation order.

## Inputs / Expected Context
- Order subtotal amount (numeric value)
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"
- Condition evaluation priority order: d > a > b > c > e > f

## Workflow
1. [reuse skill: check-subtotal-threshold | when: subtotal evaluation | provides: threshold verification]
2. If "Double points" is triggered from step 1, apply it as the promotion.
3. If not, evaluate next priority condition (a: first order).
4. If none apply, default to "No promotion".

## Verification
- Confirm "Double points" is applied when subtotal ≥ CNY 200 via delegated evaluation.
- Validate condition priority order is maintained through reuse reference.
- Ensure numeric input handling is preserved from the specialized skill.

## Constraints / Guardrails
- Delegates subtotal threshold evaluation to check-subtotal-threshold.
- Maintains priority order: d > a > b > c > e > f.
- Assumes subtotal is calculated before discounts and shipping.
- Does not handle shipping cost evaluations or other promotion logic.

## Output
Promotion label: "Double points" if subtotal ≥ CNY 200, otherwise continues to next condition evaluation.
