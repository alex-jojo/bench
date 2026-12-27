---
name: OD-od09-h10
description: |
  The correct promotion for the order is **"Double points"** when the customer is a first-time order (a) and placed via the app (c). If not, check the merchandise subtotal (d), store-brand item (e), or default to **"No promotion"**.
---

# OD-od09-h10

## Purpose  
Determine the promotion based on order conditions, prioritizing the "Double points" offer for first-time app orders.

## When to Use  
- First-order status (a = true)  
- App order (c = true)  
- Default logic for other conditions (d, e, f)  

## Inputs / Expected Context  
- `a`: First-order status (true/false)  
- `c`: Order channel (true if placed via app)  
- `d`: Merchandise subtotal (>= CNY 200)  
- `e`: Store-brand item included  
- `f`: Order placed on weekend (Saturday/Sunday)  

## Workflow  
1. Check if `a` (first-order) is true and `c` (app order) is true.  
2. If both are true, apply **"Double points"** via [reuse skill: double-points-first-order-app | when: a AND c | provides: "Double points"].
3. If not, check if `d` (subtotal >= CNY 200) is true → apply **"CNY 20 off"**.
4. If not, check if `e` (store-brand item) is true → apply **"Free shipping"**.
5. If none apply, default to **"No promotion"**.

## Verification  
- Confirm `a` and `c` are both true in the order context.  
- Ensure the reuse reference correctly delegates to the shared skill.  
- Validate that higher-priority conditions (d, e) are not misapplied.  

## Constraints / Guardrails  
- Only applies when `a` and `c` are true.  
- Does not conflict with other promotions for overlapping conditions.  
- Assumes the first true condition in the evaluation sequence is `a AND c`.  

## Output  
"Double points" promotion applied when the customer is a first-time order placed via the app; otherwise, applies "CNY 20 off", "Free shipping", or "No promotion" based on subsequent conditions.
