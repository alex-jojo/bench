---
name: OD-od11-h08
description: |
  Applies promotion logic by delegating "CNY 20 off" to a reusable rule for orders with subtotal ≥ CNY 200 and store-brand items.
---

# OD-od11-h08: Order Promotion Logic

## Purpose
Applies the correct promotion based on order conditions, delegating "CNY 20 off" to a reusable rule for store-brand items with sufficient subtotal.

## When to Use
- When the first valid condition (d and e) is true  
- Or when other conditions (a and c) are true  
- Or when no conditions are met (default)

## Inputs / Expected Context
- a: First order (zero prior completed orders)  
- b: Membership status (Member)  
- c: Order placed through the app  
- d: Subtotal ≥ CNY 200  
- e: Store-brand item included  
- f: Order placed on weekend (Saturday/Sunday)

## Workflow
1. [reuse skill: cny-20-off-store-brand | when: d and e | provides: CNY 20 off]  
2. If no promotion applied, check if a and c are true. If yes, apply "Double points".  
3. If no conditions are met, apply "No promotion" as default.

## Verification
- Confirm the reuse of "CNY 20 off" when d and e are true.  
- Validate that "Double points" is applied only when a and c are true.  
- Ensure "No promotion" is used when no conditions are met.

## Constraints / Guardrails
- Delegates "CNY 20 off" logic to cny-20-off-store-brand when d and e are true.  
- Does not override higher-priority promotions (e.g., "Double points" for members).  
- Follows condition evaluation order: d and e > a and c > default.

## Output
Applies "CNY 20 off" for orders with subtotal ≥ CNY 200 and store-brand items, or uses "Double points" for members with first-order app purchases, or "No promotion" otherwise.
