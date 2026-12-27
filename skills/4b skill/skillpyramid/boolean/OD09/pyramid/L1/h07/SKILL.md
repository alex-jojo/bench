---
name: OD-od09-h07
description: |
  Determines the correct promotion based on order conditions, incorporating a reuse reference for first-order app promotions.
---

# Promotion Determination for Orders

## Purpose  
Identify and apply the appropriate promotion based on order conditions, using a reusable first-order app promotion logic.

## When to Use  
- First-order status (a = true)  
- App order (c = true)  
- Subtotal (d = true)  
- Store-brand item (e = true)  
- Weekend (f = true)  

## Inputs / Expected Context  
- `a`: First-order status (true/false)  
- `c`: Order channel (true if placed via app)  
- `d`: Subtotal (true if ≥ CNY 200)  
- `e`: Store-brand item (true if present)  
- `f`: Weekend (true if Saturday/Sunday)  

## Workflow  
1. [reuse skill: double-points-first-order-app | when: a AND c | provides: "Double points" promotion]  
2. If the above condition is false, check if `a` (first-order) is true. If yes, apply "Double points".  
3. If the above conditions are false, check if `d` (subtotal ≥ CNY 200) is true. If yes, apply "CNY 20 off".  
4. If none of the above apply, use "No promotion".  

## Verification  
- Confirm that `a` and `c` are both true in the order context for the "Double points" promotion.  
- Ensure no higher-priority conditions (e.g., subtotal or store-brand item) override this rule.  

## Constraints / Guardrails  
- Only applicable when `a` and `c` are true for the "Double points" promotion.  
- Does not conflict with other promotions for overlapping conditions.  
- Assumes the first true condition in the evaluation sequence is `a AND c`.  

## Output  
"Double points", "CNY 20 off", or "No promotion" based on order conditions.
