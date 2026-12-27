---
name: OD-od09-h20
description: |
  Applies "Double points" promotion when the customer is a first-time order (a) and placed via the app (c), using a shared reusable skill.
---

# OD-od09-h20: Double Points for First Order via App

## Purpose  
Apply the "Double points" promotion when the customer is a first-time order placed through the app, leveraging a shared reusable skill.

## When to Use  
- First-order status (a = true)  
- App order (c = true)  
- No other conditions are prioritized over this combination.  

## Inputs / Expected Context  
- `a`: First-order status (true/false)  
- `c`: Order channel (true if placed via app)  
- Other facts (b, d, e, f) are irrelevant for this condition.  

## Workflow  
1. [reuse skill: double-points-first-order-app | when: a and c | provides: Double points]  
2. If the shared skill confirms "a and c" is true, apply "Double points" promotion.  
3. If the shared skill returns false, defer to subsequent conditions.  

## Verification  
- Confirm that `a` and `c` are both true in the order context.  
- Ensure the shared skill correctly delegates the "a and c" check.  
- Validate that the promotion is applied only when the shared skill returns true.  

## Constraints / Guardrails  
- Only applicable when `a` and `c` are true.  
- Relies on the shared skill's accurate implementation of the "a and c" condition.  
- Assumes the first true condition in the evaluation sequence is `a AND c`.  

## Output  
"Double points" promotion applied when the customer is a first-time order placed via the app.
