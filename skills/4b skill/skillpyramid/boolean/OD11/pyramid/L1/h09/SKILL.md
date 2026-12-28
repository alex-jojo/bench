---
name: OD-od11-h09
description: |
  Applies "Double points" promotion for first orders placed via app with subtotal ≥ CNY 200, with fallback to "CNY 20 off" for store-brand items.
---

# Double Points for First Orders via App with Subtotal ≥ CNY 200

## Purpose
Applies "Double points" promotion for first orders placed via app with subtotal ≥ CNY 200, with fallback to "CNY 20 off" for store-brand items.

## When to Use
- When the customer has a first order (a = true), placed via the app (c = true), and subtotal ≥ CNY 200 (d = true)  
- Or when the order includes a store-brand item (e = true) and subtotal ≥ CNY 200 (d = true)  

## Inputs / Expected Context
- a: First order status  
- c: Order placed via app  
- d: Subtotal ≥ CNY 200  
- e: Store-brand item included  

## Workflow
1. Check if `a`, `c`, and `d` are all true. If so, apply "Double points" promotion.  
2. If the above condition is false, check if `d` and `e` are both true. If so, apply "CNY 20 off" promotion via [reuse skill: cny-20-off-store-brand | when: d and e | provides: CNY 20 off promotion].  
3. If neither condition is met, apply default "No promotion".  

## Verification
- Confirm the order meets the first condition (a, c, d) or the shared part condition (d, e).  
- Validate the promotion applies correctly based on the first true condition.  

## Constraints / Guardrails
- "Double points" takes precedence over "CNY 20 off" when both conditions are met.  
- Only applies to orders with first-order status (a) or store-brand items (e).  

## Output
"Double points" promotion applied if a, c, and d are true.  
"CNY 20 off" promotion applied if d and e are true (via reuse reference).  
"No promotion" applied if neither condition is met.
