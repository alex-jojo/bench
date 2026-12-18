---
name: check-subtotal-threshold
description: |
  Evaluates whether the merchandise subtotal meets the CNY 200 threshold for "Double points" promotion
---

# Subtotal Threshold Evaluation

## Purpose
Determines if the order subtotal meets the CNY 200 threshold to trigger "Double points" promotion.

## When to Use
When evaluating promotions based on merchandise subtotal before discounts and shipping.

## Inputs / Expected Context
- Order subtotal amount (numeric value)
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
1. Verify the subtotal amount is a numeric value.
2. Compare the subtotal to CNY 200:
   - If subtotal ≥ CNY 200, apply "Double points" promotion.
   - If subtotal < CNY 200, continue to evaluate other conditions.

## Verification
- Confirm "Double points" is applied when subtotal ≥ CNY 200.
- Validate numeric input handling and threshold comparison logic.

## Constraints / Guardrails
- Only evaluates the subtotal threshold (d) condition.
- Does not handle other conditions (a, b, c, e, f).
- Assumes subtotal is calculated before discounts and shipping.

## Output
Promotion label: "Double points" if subtotal ≥ CNY 200, otherwise continues to next condition.
