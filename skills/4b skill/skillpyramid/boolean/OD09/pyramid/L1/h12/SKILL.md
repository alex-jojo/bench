---
name: OD-od09-h12
description: |
  Applies "Double points" promotion when the customer is a member (b is true), but the order was placed via the website (c is false), the subtotal is below 200 (d is false), and the order was on Wednesday (f is false). The three conditions must use each fact once. The only true condition is **b (member)**, which triggers the "Double points" promotion.
---

# Double Points for Member Orders

## Purpose  
Identify and apply the "Double points" promotion for member orders under specific conditions.

## When to Use  
- Customer is a member (b = true)  
- Order placed via website (c = false)  
- Subtotal below 200 (d = false)  
- Order placed on Wednesday (f = false)  

## Inputs / Expected Context  
- `b`: Member status (true/false)  
- `c`: Order channel (true if placed via app)  
- `d`: Subtotal (true if ≥200)  
- `e`: Store-brand item (true if included)  
- `f`: Order day (true if Saturday/Sunday)  

## Workflow  
1. Check if `b` (member) is true.  
2. [reuse skill: double-points-first-order-app | when: a and c | provides: Double points promotion]  
3. If the reuse skill's conditions are met, apply "Double points".  
4. If not, evaluate other conditions (e.g., d, e, f).  
5. If none apply, default to "No promotion".  

## Verification  
- Confirm `b` is true and other conditions (c, d, f) are false.  
- Ensure the reuse skill's logic (a and c) is not applicable here due to c being false.  
- Validate that "Double points" is applied only when `b` is true and no higher-priority conditions override it.  

## Constraints / Guardrails  
- Only applicable when `b` is true and other conditions (c, d, f) are false.  
- Does not conflict with other promotions for overlapping conditions.  
- Assumes the first true condition in the evaluation sequence is `b`.  

## Output  
"Double points" promotion applied when the customer is a member (b = true) and no other conditions override it.
