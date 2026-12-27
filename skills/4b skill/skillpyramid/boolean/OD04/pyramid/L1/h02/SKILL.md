---
name: OD-od04-h02
description: |
  Applies "CNY 20 off" promotion for orders meeting the first condition, and delegates to "Double points" promotion when applicable.
---

# Check CNY 20 Off Promotion

## Purpose
Applies "CNY 20 off" promotion for orders meeting the first condition, and delegates to "Double points" promotion when applicable.

## When to Use
When the merchandise subtotal is ≥ 200 CNY and the order does not include a store-brand item.

## Inputs / Expected Context
- `d`: Boolean indicating if merchandise subtotal ≥ 200 CNY
- `e`: Boolean indicating if order includes store-brand items
- `a`: Boolean indicating if customer is a first-time orderer
- `b`: Boolean indicating membership status
- `c`: Boolean indicating order was placed via app
- `f`: Boolean indicating order was placed on weekend

## Workflow
1. Check if (d is true and e is false) → [reuse skill: check-cny-20-off | when: d and not e | provides: "CNY 20 off"]
2. If false, check if (b or c) → apply "Free shipping"
3. If false, check if a is true → [reuse skill: check-first-order-for-double-points | when: a | provides: "Double points"]
4. If false, apply "No promotion"

## Verification
Confirm "CNY 20 off" is applied when d is true and e is false. Validate "Double points" is applied when a is true and first two conditions are false.

## Constraints / Guardrails
- Only applies "CNY 20 off" when d is true and e is false
- Delegates to "Double points" promotion only when a is true and first two conditions are false
- Does not override other conditions (b, c, f) as they are handled by separate skills

## Output
"CNY 20 off" if first condition is true, otherwise delegates to "Double points" promotion when applicable, or "No promotion" as default
