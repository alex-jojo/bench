---
name: OD-od09-h15
description: |
  Applies "Double points" promotion based on first-order and app order conditions, delegating to a reusable skill.
---

# Double Points for First Order via App

## Purpose  
Identify and apply the "Double points" promotion for first-time orders placed through the app, using a reusable skill.

## When to Use  
- First-order status (a = true)  
- App order (c = true)  
- No other conditions are prioritized over this combination.  

## Inputs / Expected Context  
- `a`: First-order status (true/false)  
- `c`: Order channel (true if placed via app)  
- Other facts (b, d, e, f) are irrelevant for this condition.  

## Workflow  
1. Check if `a` (first-order) is true.  
2. Check if `c` (app order) is true.  
3. [reuse skill: double-points-first-order-app | when: a = true AND c = true | provides: "Double points" promotion]  
4. If the reuse skill returns "Double points", apply it.  
5. If either `a` or `c` is false, defer to subsequent conditions.  

## Verification  
- Confirm that `a` and `c` are both true in the order context.  
- Ensure no higher-priority conditions (e.g., subtotal or store-brand item) override this rule.  

## Constraints / Guardrails  
- Only applicable when `a` and `c` are true.  
- Does not conflict with other promotions for overlapping conditions.  
- Assumes the first true condition in the evaluation sequence is `a AND c`.  

## Output  
"Double points" promotion applied when the customer is a first-time order placed via the app.
