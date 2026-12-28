---
name: OD-od11-h02
description: |
  Applies promotion rules based on order conditions, prioritizing specific criteria and reusing the "CNY 20 off" promotion for store-brand items.
---

# OD-od11-h02: Promotion Logic for Orders

## Purpose
Applies promotion rules based on order conditions, prioritizing specific criteria and reusing the "CNY 20 off" promotion for store-brand items.

## When to Use
- When the customer's first order (a = true)  
- Or the order is placed through the app (c = true) and the customer is a member (b = true)  
- Or the order meets the "CNY 20 off" criteria (d and e = true)  
- Otherwise, defaults to "No promotion"

## Inputs / Expected Context
- a: Customer's first order  
- b: Membership status  
- c: Order placed through the app  
- d: Subtotal ≥ CNY 200  
- e: Store-brand item included  

## Workflow
1. If `a` (first order) is true, apply "Double points" promotion.  
2. Else if `c` (app) and `b` (member) are true, apply "CNY 20 off" promotion.  
3. Else if `d` (subtotal ≥ CNY 200) and `e` (store-brand item) are true, [reuse skill: cny-20-off-store-brand | when: d and e | provides: CNY 20 off].  
4. Otherwise, apply "No promotion" as default.

## Verification
- Confirm `a`, `b`, `c`, `d`, and `e` values match the order's facts.  
- Validate that the reused "CNY 20 off" promotion is applied when `d` and `e` are true.  

## Constraints / Guardrails
- Prioritizes higher-priority conditions (e.g., first order) over lower ones.  
- The "CNY 20 off" reuse reference does not override other promotions.  
- Only applies when `d` and `e` are both true.  

## Output
Promotion applied based on order conditions, with "CNY 20 off" reused for store-brand items meeting the threshold.
