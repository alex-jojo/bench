---
name: od-od02-h10
description: |
  Apply "CNY 20 off" promotion if customer's first order (a) and subtotal ≥ CNY 200 (d), reusing shared subtotal check
---

# Apply CNY 20 Off for First-Order Customers

## Purpose
Determine if "CNY 20 off" promotion applies to first-time customers based on subtotal threshold

## When to Use
When evaluating promotions for customers with zero prior orders (a=true)

## Inputs / Expected Context
- Customer order history (to confirm a=true)
- Merchandise subtotal amount (before discounts and shipping)
- Access to [reuse skill: check-subtotal-for-cny20-off | when: subtotal evaluation | provides: CNY 200 threshold check]

## Workflow
1. Confirm customer has zero prior completed orders (a=true)
2. [reuse skill: check-subtotal-for-cny20-off | when: subtotal evaluation | provides: CNY 200 threshold check]
3. If both a=true and subtotal ≥ CNY 200, apply "CNY 20 off" promotion
4. If either condition fails, proceed to evaluate other promotion conditions
5. Default to "No promotion" if all conditions fail

## Verification
- Confirm a=true through order history records
- Validate subtotal calculation matches [reuse skill] output
- Ensure promotion application aligns with both conditions

## Constraints / Guardrails
- Only applies to first-time customers (a=true)
- Relies on [reuse skill] for accurate subtotal evaluation
- Does not consider other factors like membership status or order channel

## Output
"CNY 20 off" promotion applied if conditions met, otherwise false
