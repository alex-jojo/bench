---
name: OD-od09-h02
description: |
  Determines promotion based on condition prioritization. Uses reuse reference for "Double points" when first-order and app order conditions are met.
---

# Promotion Determination for Order Context

## Purpose  
Evaluate promotion based on condition prioritization, delegating "Double points" logic to a specialized skill when applicable.

## When to Use  
- First-order status (a = true)  
- App order (c = true)  
- Subtotal ≥ CNY 200 (d = true)  
- Store-brand item (e = true)  
- Weekend order (f = true)  

## Inputs / Expected Context  
- `a`: First-order status (true/false)  
- `c`: Order channel (true if placed via app)  
- `d`: Subtotal ≥ CNY 200 (true/false)  
- `e`: Store-brand item included (true/false)  
- `f`: Weekend order (true/false)  
- `b`: Membership status (Member/Regular)  

## Workflow  
1. [reuse skill: double-points-first-order-app | when: a AND c | provides: Double points promotion]  
2. If first condition (a) is true but promotion is invalid, check next conditions:  
   a. If `c` (app order) is true, apply "Free shipping"  
   b. If `d` (subtotal ≥ 200) is true, apply "CNY 20 off"  
   c. If `e` (store-brand item) is true, apply "Free shipping"  
   d. If `f` (weekend) is true, apply "Free shipping"  
3. Default to "No promotion" if none of the conditions apply  

## Verification  
- Confirm `a` and `c` are both true to trigger reuse of double-points-first-order-app.  
- Validate that higher-priority conditions (e.g., subtotal) override lower-priority ones.  
- Ensure "Double points" is only applied when `a` and `c` are both true.  

## Constraints / Guardrails  
- Reuse reference only applies when `a` AND `c` are true.  
- "Double points" takes precedence over other promotions for overlapping conditions.  
- Does not conflict with other promotions for non-overlapping conditions.  

## Output  
"Double points", "CNY 20 off", "Free shipping", or "No promotion" based on condition prioritization.
