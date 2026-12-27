---
name: OD-od09-h16
description: |
  Applies "CNY 20 off" promotion when the order meets d (subtotal ≥ CNY 200) and e (store-brand item), after checking for higher-priority promotions.
---

# CNY 20 Off for Store-Brand Items with Minimum Subtotal  

## Purpose  
Identify and apply the "CNY 20 off" promotion for orders with a store-brand item and minimum subtotal, after checking for higher-priority promotions.

## When to Use  
- Subtotal ≥ CNY 200 (d = true)  
- Store-brand item (e = true)  
- No higher-priority promotions (e.g., "Double points" for first-order app users) apply.  

## Inputs / Expected Context  
- `d`: Merchandise subtotal ≥ CNY 200 (true/false)  
- `e`: Order includes a store-brand item (true/false)  
- `a`: First-order status (true/false)  
- `c`: Order placed via app (true/false)  

## Workflow  
1. [reuse skill: double-points-first-order-app | when: a AND c | provides: "Double points" promotion]  
   - If the customer is a first-time order (a = true) and placed via the app (c = true), apply "Double points" promotion.  
2. If the above condition is false, check if `d` (subtotal ≥ CNY 200) and `e` (store-brand item) are both true.  
3. If both are true, apply "CNY 20 off" promotion.  
4. If neither condition is met, defer to subsequent promotions or default to "No promotion".  

## Verification  
- Confirm that `a` and `c` are false before checking `d` and `e`.  
- Ensure the "Double points" promotion is not applied when `a` and `c` are false.  
- Validate that "CNY 20 off" is applied only when `d` and `e` are true and no higher-priority promotions apply.  

## Constraints / Guardrails  
- Only applies "CNY 20 off" after checking for "Double points" promotion.  
- Does not conflict with other promotions for overlapping conditions.  
- Assumes the first true condition in the evaluation sequence is `a AND c` or `d AND e`.  

## Output  
"CNY 20 off" promotion applied when the order meets d (subtotal ≥ CNY 200) and e (store-brand item), after checking for higher-priority promotions.
