---
name: od-od04-h01
description: |
  Determines promotion based on first order condition (a) and reuses subtotal evaluation logic from check-subtotal-threshold for condition (d)
---

# First Order Promotion Check

## Purpose
Applies "Double points" promotion when the order is the customer's first order (condition a), with delegated subtotal evaluation for condition (d).

## When to Use
When evaluating promotions for orders where the first condition (a) is true, or when checking subtotal threshold (d) via shared logic.

## Inputs / Expected Context
- Customer order history (to verify first order status)
- Merchandise subtotal amount (for delegated condition d evaluation)
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
1. Check if the order is the customer's first order (condition a):
   - [reuse skill: check-subtotal-threshold | when: evaluating condition d | provides: subtotal ≥ CNY 200 check]
   - If true, apply "Double points" promotion.
2. If condition a is false, evaluate other conditions sequentially:
   - Check condition d (subtotal ≥ CNY 200) using shared logic from check-subtotal-threshold.
   - Continue to next conditions if d is false.
3. If no conditions are met, default to "No promotion".

## Verification
- Confirm "Double points" is applied when condition a is true.
- Validate subtotal evaluation logic is correctly delegated to check-subtotal-threshold for condition d.

## Constraints / Guardrails
- Only evaluates condition a directly.
- Delegates condition d evaluation to check-subtotal-threshold.
- Assumes proper input validation for order history and subtotal data.

## Output
Promotion label: "Double points" if condition a is true, otherwise continues to evaluate other conditions.
