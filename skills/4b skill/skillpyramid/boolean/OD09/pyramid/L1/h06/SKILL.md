---
name: OD-od09-h06
description: |
  Applies "Double points" promotion when the customer placed the order through the app (c) and the order includes a store-brand item (e).
---

# Double Points for App Order with Store-Brand Item  

## Purpose  
Identify and apply the "Double points" promotion for app orders containing store-brand items.  

## When to Use  
- Order placed via app (c = true)  
- Order includes store-brand item (e = true)  
- No other conditions (a, b, d, f) are prioritized over this combination.  

## Inputs / Expected Context  
- `c`: Order channel (true if placed via app)  
- `e`: Store-brand item presence (true if order includes store-brand item)  
- Other facts (a, b, d, f) are irrelevant for this condition.  

## Workflow  
1. Check if `c` (app order) is true.  
2. Check if `e` (store-brand item) is true.  
3. If both are true, apply "Double points" as the promotion.  
4. If either is false, defer to subsequent conditions.  

## Verification  
- Confirm that `c` and `e` are both true in the order context.  
- Ensure no higher-priority conditions (e.g., first-order or subtotal) override this rule.  

## Constraints / Guardrails  
- Only applicable when `c` and `e` are true.  
- Does not conflict with other promotions for overlapping conditions.  
- Assumes the first true condition in the evaluation sequence is `c AND e`.  

## Output  
[reuse skill: double-points-first-order-app | when: a and c | provides: Double points]  
"Double points" promotion applied when the customer is a first-time order placed via the app.
