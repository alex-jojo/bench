---
name: OD-od05-h13
description: |
  Determines the promotion based on membership status and other conditions, with reuse of free shipping for weekend orders.
---

# OD-od05-h13

## Purpose
Applies promotions based on customer membership, order placement method, and weekend status.

## When to Use
When the customer is a Member (b = true), placed via the app (c = true), or the order is on a weekend (f = true).

## Inputs / Expected Context
- b: Membership status (true = Member)
- c: Order placed via the app (true = via app)
- f: Order placed on Saturday or Sunday (true = weekend)
- d: Subtotal ≥ 200 (true/false)
- e: Order includes store-brand item (true/false)

## Workflow
1. Check if the order is on a weekend (f = true).  
   [reuse skill: free-shipping-on-weekend | when: f = true | provides: "Free shipping"]  
2. If the above condition is true, apply "Free shipping" promotion.  
3. Else, check if the customer is a Member (b = true).  
   If true, apply "CNY 20 off" promotion.  
4. Else, evaluate other conditions (c, d, e) in order.  
   If any condition is true, apply the corresponding promotion.  
5. If none of the conditions are met, apply "No promotion".

## Verification
- Confirm the order day (f) and membership status (b) to ensure correct promotion application.  
- Validate that "Free shipping" is applied only when f = true and not conflicting with other promotions.

## Constraints / Guardrails
- "Free shipping" takes precedence over other promotions when f = true.  
- "CNY 20 off" is only applied if b = true and no higher-priority promotion is active.  
- Assumes f is correctly evaluated as true for weekend orders.

## Output
"Free shipping", "CNY 20 off", or "No promotion" based on the first true condition.
