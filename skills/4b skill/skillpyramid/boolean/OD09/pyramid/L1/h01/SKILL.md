---
name: OD-od09-h01
description: |
  Apply "Free shipping" when the order is placed on Saturday (f is true), after checking for higher-priority promotions like "Double points" for first-time app orders.
---

# OD-od09-h01 (Rewritten)

## Purpose  
Apply "Free shipping" when the order is placed on Saturday (f is true), after checking for higher-priority promotions like "Double points" for first-time app orders.

## When to Use  
- Order placed on Saturday (f is true)  
- No higher-priority promotions (e.g., "Double points" for first-time app orders) apply  

## Inputs / Expected Context  
- `f`: Order placed on Saturday (true/false)  
- `a`: First-order status (true/false)  
- `c`: Order channel (true if placed via app)  
- Other facts (b, d, e) are irrelevant for this condition  

## Workflow  
1. [reuse skill: double-points-first-order-app | when: a AND c | provides: "Double points" promotion]  
2. If the above condition is false, check if `f` (Saturday) is true.  
3. If `f` is true, apply "Free shipping" as the promotion.  
4. If neither condition is true, apply the default promotion.  

## Verification  
- Confirm that `a` and `c` are both true before checking `f`.  
- Ensure no higher-priority conditions (e.g., "Double points") override this rule.  

## Constraints / Guardrails  
- Only applies when `f` is true after ruling out higher-priority promotions.  
- Does not conflict with other promotions for overlapping conditions.  
- Assumes the first true condition in the evaluation sequence is `f` if higher-priority conditions fail.  

## Output  
"Free shipping" promotion applied when the order is placed on Saturday (f is true), after checking for higher-priority promotions.
