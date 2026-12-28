---
name: OD-od11-h04
description: |
  Applies "Free shipping" when an order meets specific conditions and delegates "CNY 20 off" logic to a shared promotion rule.
---

# OD-od11-h04: Free Shipping Promotion Logic

## Purpose
Applies "Free shipping" when an order meets specific conditions and delegates "CNY 20 off" logic to a shared promotion rule.

## When to Use
- When the order includes a store-brand item (e), has a subtotal ≥ CNY 200 (d), and was placed on Saturday (f).

## Inputs / Expected Context
- d: Subtotal ≥ CNY 200  
- e: Store-brand item included  
- f: Order placed on Saturday  
- [reuse skill: cny-20-off-store-brand | when: d and e | provides: "CNY 20 off" promotion]

## Workflow
1. Check if `d` (subtotal ≥ CNY 200) is true.  
2. Check if `e` (store-brand item) is true.  
3. Check if `f` (Saturday) is true.  
4. If all three conditions (d, e, f) are true, apply "Free shipping".  
5. If not, delegate to [reuse skill: cny-20-off-store-brand | when: d and e | provides: "CNY 20 off" promotion].  
6. If "CNY 20 off" is not applicable, evaluate `b OR c` for "CNY 20 off", and finally `a` for "Double points".

## Verification
- Confirm `d`, `e`, and `f` are true for "Free shipping".  
- Verify `d` and `e` are true for "CNY 20 off" via shared skill.  

## Constraints / Guardrails
- "Free shipping" takes precedence over "CNY 20 off" when all three conditions are met.  
- Shared promotion logic is only applied when "Free shipping" conditions are not satisfied.  

## Output
"Free shipping" applied when d, e, and f are true. Otherwise, delegates to "CNY 20 off" promotion for d and e.
