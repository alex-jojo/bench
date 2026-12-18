---
name: od-od04-h19
description: |
  Evaluates promotion based on order placement day (Saturday/Sunday) and delegates subtotal threshold checks to a shared skill
---

# Order Day Promotion Evaluation

## Purpose
Determines if an order placed on Saturday or Sunday triggers the "Double points" promotion, delegating subtotal threshold checks to a shared skill.

## When to Use
When evaluating promotions based on order placement day (Saturday/Sunday) and requiring delegation of subtotal threshold checks.

## Inputs / Expected Context
- Order placement day (fact f)
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"
- Reuse reference to check-subtotal-threshold for subtotal evaluation

## Workflow
1. Check if order was placed on Saturday (fact f):
   - [reuse skill: check-subtotal-threshold | when: d | provides: subtotal evaluation]
   - If subtotal ≥ CNY 200, apply "Double points" promotion
   - If subtotal < CNY 200, continue to evaluate other conditions
2. If fact f is true and no earlier condition was met, apply "Double points" promotion

## Verification
- Confirm "Double points" is applied when order is placed on Saturday/Sunday and subtotal ≥ CNY 200
- Validate delegation of subtotal evaluation to check-subtotal-threshold
- Ensure numeric input handling and threshold comparison logic from check-subtotal-threshold is preserved

## Constraints / Guardrails
- Only evaluates order placement day (f) and delegates subtotal threshold (d) checks
- Assumes subtotal is calculated before discounts and shipping
- Does not handle other conditions (a, b, c, e)

## Output
Promotion label: "Double points" if order is placed on Saturday/Sunday and subtotal ≥ CNY 200, otherwise continues to next condition
