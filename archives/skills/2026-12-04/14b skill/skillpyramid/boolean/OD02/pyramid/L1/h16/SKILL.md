---
name: od-od02-h16
description: |
  **Skill for Instance H16** with reused subtotal check
---

# Skill for Instance H16

## Purpose
Apply "Double points" promotion when customer places first order (a) and merchandise subtotal meets CNY 200 threshold (d)

## When to Use
When evaluating promotion eligibility for the specific case of first-time orders with sufficient subtotal

## Inputs / Expected Context
- Customer order data including prior_completed_orders status
- Merchandise subtotal amount (before discounts and shipping)
- Promotion evaluation context with access to facts a and d

## Workflow
1. Confirm that `a` is true (prior_completed_orders = 0)
2. [reuse skill: check-subtotal-for-cny20-off | when: evaluating promotion eligibility | provides: verifies if subtotal ≥ CNY 200]
3. If both `a` is true and the subtotal check returns true, apply "Double points" promotion
4. If either `a` is false or the subtotal check returns false, proceed to check other conditions (e.g., `b` + `c` for "CNY 20 off", `e` + `f` for "Free shipping")
5. Default to "No promotion" if none of the conditions are met

## Verification
- Confirm `a` status matches order history
- Validate subtotal calculation matches the reused check-subtotal-for-cny20-off logic
- Ensure promotion application aligns with the combined a + d condition

## Constraints / Guardrails
- Only applies to "Double points" promotion in first-time order scenarios
- Depends on accurate subtotal calculation from check-subtotal-for-cny20-off
- Does not consider other factors like membership status or order channel

## Output
"Double points" promotion when conditions are met, or fallback to other promotions/default
