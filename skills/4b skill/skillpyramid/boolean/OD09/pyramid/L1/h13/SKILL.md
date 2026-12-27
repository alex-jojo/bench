---
name: OD-od09-h13
description: |
  Applies "CNY 20 off" promotion when the order includes a store-brand item (e) and was placed on Saturday (f). Prioritizes (e) as the second condition, with a reuse reference to the "Double points" promotion for first-order app users.
---

# CNY 20 Off for Store-Brand Item on Saturday

## Purpose  
Identify and apply the "CNY 20 off" promotion for orders with store-brand items placed on Saturday.

## When to Use  
- Store-brand item (e = true)  
- Saturday order (f = true)  
- No other conditions are prioritized over this combination.  

## Inputs / Expected Context  
- `e`: Store-brand item (true/false)  
- `f`: Order day (true if Saturday)  
- Other facts (a, c, d) are irrelevant for this condition.  

## Workflow  
1. Check if `e` (store-brand item) is true.  
2. If `e` is true, apply "CNY 20 off" **before** checking other conditions.  
3. If `e` is false, check `d` (subtotal ≥ 200) for "Free shipping".  
4. If `d` is false, check `a` (first-order) for "Double points" promotion.  
5. If all conditions are false, apply "No promotion".  

## Verification  
- Confirm `e` is true in the order context.  
- Ensure "CNY 20 off" is applied before other promotions.  
- Validate that "Double points" is only applied if `a` and `c` are true.  

## Constraints / Guardrails  
- Only applies when `e` is true and `f` is true.  
- Does not conflict with other promotions for overlapping conditions.  
- Assumes the first true condition in the evaluation sequence is `e`.  

## Output  
"CNY 20 off" promotion applied when the order includes a store-brand item placed on Saturday.  

[reuse skill: double-points-first-order-app | when: a = true and c = true | provides: Double points promotion]
