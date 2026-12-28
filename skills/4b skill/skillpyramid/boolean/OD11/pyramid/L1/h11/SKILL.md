---
name: OD-od11-h11
description: |
  Determines the correct promotion based on order conditions, delegating to the "CNY 20 off" promotion when applicable.
---

# OD-od11-h11: Promotion Decision for First Orders

## Purpose
Applies the correct promotion based on order conditions, prioritizing the "CNY 20 off" promotion when applicable.

## When to Use
- When the order is a first order (a = true)  
- When the customer is a member (b = true)  
- Or when the order meets the "CNY 20 off" criteria (d = true and e = true)  

## Inputs / Expected Context
- a: First order status  
- b: Membership status  
- d: Subtotal ≥ CNY 200  
- e: Store-brand item included  

## Workflow
1. Check if `d` (subtotal ≥ CNY 200) and `e` (store-brand item) are true.  
   [reuse skill: cny-20-off-store-brand | when: d and e | provides: "CNY 20 off" promotion]  
2. If the above condition is met, apply "CNY 20 off" promotion.  
3. If not, check if `a` (first order) and `b` (member) are true.  
4. If both are true, apply "Double points" promotion.  
5. If none of the above conditions are met, default to "No promotion".  

## Verification
- Confirm the order meets the criteria for "CNY 20 off" (d and e).  
- Verify the order is a first order (a) and member (b) if "Double points" is applied.  

## Constraints / Guardrails
- Prioritizes "CNY 20 off" over "Double points" when both conditions are met.  
- Does not override higher-priority promotions (e.g., "Double points" for members).  

## Output
Applies "CNY 20 off" promotion when d and e are true, otherwise applies "Double points" for first orders and members, or defaults to "No promotion".
