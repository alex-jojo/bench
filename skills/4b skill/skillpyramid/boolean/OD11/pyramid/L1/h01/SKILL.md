---
name: OD-od11-h01
description: |
  Evaluates order promotions based on membership, app usage, store-brand items, and subtotal thresholds, with reuse of the "CNY 20 off" promotion for store-brand items with sufficient subtotal.
---

# OD-od11-h01: Order Promotion Logic

## Purpose
Applies promotions based on customer attributes, order content, and subtotal thresholds, using a reusable "CNY 20 off" rule for store-brand items with sufficient subtotal.

## When to Use
- When the order includes a store-brand item (e = true) and subtotal ≥ CNY 200 (d = true)
- Or when the customer is a member (b = true) and used the app (c = true)
- Or when the order was placed on Saturday/Sunday (f = true)

## Inputs / Expected Context
- b: Membership status (true = "Member")
- c: Order placed via app (true = "Yes")
- d: Subtotal ≥ CNY 200 (true = "Yes")
- e: Store-brand item included (true = "Yes")
- f: Order placed on weekend (true = "Yes")

## Workflow
1. [reuse skill: cny-20-off-store-brand | when: d and e | provides: "CNY 20 off"]  
   - Check if `d` (subtotal ≥ CNY 200) and `e` (store-brand item) are both true.  
   - If true, apply "CNY 20 off" promotion.  
2. Else, check if `b` (member) and `c` (app) are both true.  
   - If true, apply "Double points" promotion.  
3. Else, check if `f` (weekend) is true.  
   - If true, apply "Free shipping" promotion.  
4. Else, apply "No promotion".

## Verification
- Confirm `d` and `e` are true for "CNY 20 off".  
- Validate `b` and `c` for "Double points".  
- Check `f` for "Free shipping".  
- Ensure no promotion is applied if none of the conditions are met.

## Constraints / Guardrails
- "CNY 20 off" only applies when both `d` and `e` are true.  
- "Double points" takes precedence over "CNY 20 off" if both conditions are met.  
- "Free shipping" is applied only if no higher-priority promotions are valid.  
- No promotion is applied if none of the conditions are satisfied.

## Output
Applies "CNY 20 off", "Double points", "Free shipping", or "No promotion" based on the evaluated conditions.
