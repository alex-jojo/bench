---
name: cny-20-off-store-brand
description: |
  Applies a "CNY 20 off" promotion when the order subtotal meets the threshold and includes a store-brand item.
---

# CNY 20 Off for Store-Brand Items

## Purpose
Provides a reusable promotion rule for orders with a subtotal of at least CNY 200 and store-brand items.

## When to Use
- When the merchandise subtotal is ≥ CNY 200 (d = true)  
- And the order includes a store-brand item (e = true)  

## Inputs / Expected Context
- d: Subtotal ≥ CNY 200  
- e: Store-brand item included  

## Workflow
1. Check if `d` (subtotal ≥ CNY 200) is true.  
2. Check if `e` (store-brand item) is true.  
3. If both conditions are true, apply "CNY 20 off" promotion.  

## Verification
- Confirm the subtotal meets the threshold (≥ CNY 200).  
- Verify the order includes a store-brand item.  

## Constraints / Guardrails
- Only applies to orders with both `d` and `e` true.  
- Does not override higher-priority conditions (e.g., "Double points" for members).  

## Output
"CNY 20 off" promotion applied when both `d` and `e` are true.
