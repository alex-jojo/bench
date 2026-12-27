---
name: OD-od09-h08
description: |
  Applies promotions based on order conditions, with prioritization of "Double points" for first-order app users.
---

# Order Promotion Logic

## Purpose  
Determine the applicable promotion based on order conditions, prioritizing "Double points" for first-order app users.

## When to Use  
- First-order status (a = true)  
- App order (c = true)  
- Subtotal ≥ CNY 200 (d = true)  
- Saturday/Sunday (f = true)  

## Inputs / Expected Context  
- `a`: First-order status (true/false)  
- `b`: Member status (true/false)  
- `c`: App order (true/false)  
- `d`: Subtotal ≥ CNY 200 (true/false)  
- `e`: Store-brand item (true/false)  
- `f`: Weekend (Saturday/Sunday)  

## Workflow  
1. [reuse skill: double-points-first-order-app | when: a and c | provides: Double points]  
   - If true, apply "Double points" promotion.  
2. Else, check if `d` (subtotal ≥ CNY 200) and `c` (app) are both true.  
   - If true, apply "CNY 20 off" promotion.  
3. Else, check if `f` (weekend) is true.  
   - If true, apply "Free shipping" promotion.  
4. Else, apply "No promotion" by default.  

## Verification  
- Confirm that `a` and `c` are both true in the order context for "Double points".  
- Ensure "CNY 20 off" is applied when `d` and `c` are true.  
- Validate "Free shipping" is triggered on weekends.  
- Confirm "No promotion" is used when none of the conditions are met.  

## Constraints / Guardrails  
- "Double points" only applies when `a` and `c` are true.  
- "CNY 20 off" takes precedence over other conditions if `d` and `c` are true.  
- "Free shipping" is only applicable on weekends.  
- No conflicts with other promotions for overlapping conditions.  

## Output  
"Double points", "CNY 20 off", "Free shipping", or "No promotion" based on order conditions.
