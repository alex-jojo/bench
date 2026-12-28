---
name: OD-od11-h16
description: |
  Applies promotion logic based on order conditions, delegating "CNY 20 off" logic to a reusable skill.
---

# OD-od11-h16

## Purpose
Determines the promotion based on order conditions, delegating "CNY 20 off" logic to a reusable skill.

## When to Use
- When the customer has 2 prior orders (a = false), is a member (b = true), placed via app (c = true), subtotal ≥ CNY 200 (d = true), third-party brands (e = false), and ordered on Saturday (f = true).

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App order status
- d: Subtotal ≥ CNY 200
- e: Store-brand item included
- f: Order day (Saturday/Sunday)

## Workflow
1. [reuse skill: cny-20-off-store-brand | when: d and e | provides: CNY 20 off]  
   - If the subtotal is ≥ CNY 200 and the order includes a store-brand item, apply "CNY 20 off".
2. If the above condition fails, check if the customer is a member (b = true) and placed via app (c = true). If true, apply "Double points".
3. If the above conditions fail, check if the order was placed on Saturday or Sunday (f = true). If true, apply "Free shipping".
4. If none of the conditions are met, apply "No promotion".

## Verification
- Confirm the subtotal meets the threshold (≥ CNY 200) and store-brand item inclusion (e) for "CNY 20 off".
- Validate membership and app order status for "Double points".
- Check the order day for "Free shipping".
- Ensure all conditions are explicitly false to trigger "No promotion".

## Constraints / Guardrails
- "CNY 20 off" takes precedence over other promotions.
- "Double points" and "Free shipping" are only applied if their respective conditions are met.
- "No promotion" is the default when all three conditions fail.

## Output
"Double points", "CNY 20 off", "Free shipping", or "No promotion" based on the evaluated conditions.
