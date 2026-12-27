---
name: OD-od04-h13
description: |
  Applies "Double points" promotion based on first-order eligibility, prioritizing it over "CNY 20 off" criteria.
---

# Check First Order for Double Points and CNY 20 Off

## Purpose
Applies "Double points" promotion based on first-order eligibility, prioritizing it over "CNY 20 off" criteria.

## When to Use
When the order meets either:
1. First-order eligibility (a = true) for "Double points"
2. Subtotal ≥ CNY 200 and includes store-brand item for "CNY 20 off"

## Inputs / Expected Context
- `a`: Boolean indicating first-time order status
- `d`: Merchandise subtotal before discounts
- `e`: Order includes store-brand item
- `f`: Order placed on weekend

## Workflow
1. Check if customer is first-time orderer (a = true):
   [reuse skill: check-first-order-for-double-points | when: a = true | provides: "Double points" promotion]
2. If not first-order:
   a. Check if merchandise subtotal ≥ CNY 200 (d = true)
   b. Check if order includes store-brand item (e = true)
   c. If both conditions are true, apply "CNY 20 off" promotion
   d. If either condition is false, apply default promotion

## Verification
Confirm "Double points" is applied when a = true, and "CNY 20 off" is applied when d ≥ 200 and e = true. Validate that first-order check takes precedence over other conditions.

## Constraints / Guardrails
- First-order check (a) is handled by external skill
- Only applies "CNY 20 off" when neither a = true nor other conditions are met
- Does not consider membership status (b), app usage (c), or weekend placement (f) for this promotion

## Output
"Double points" promotion if a = true, otherwise "CNY 20 off" if d ≥ 200 and e = true, else default promotion
