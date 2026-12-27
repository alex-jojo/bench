---
name: OD-od05-h01
description: |
  Determines the correct promotion based on order conditions, delegating weekend promotions to a reusable skill.
---

# OD-od05-h01

## Purpose
Applies "Double points" for first orders, "CNY 20 off" for store-brand items over 200 CNY, and delegates weekend promotions to a reusable skill.

## When to Use
- First order (a = true)
- Store-brand item (e = true) with subtotal ≥ CNY 200 (d = true)
- Weekend order (f = true)

## Inputs / Expected Context
- a: First order (true/false)
- d: Subtotal ≥ CNY 200 (true/false)
- e: Store-brand item (true/false)
- f: Order placed on Saturday/Sunday (true/false)

## Workflow
1. Check if the order is a first order (a = true).
   - If true, apply "Double points".
2. Else, check if d (subtotal ≥ CNY 200) and e (store-brand item) are both true.
   - If true, apply "CNY 20 off".
3. Else, check if the order is placed on Saturday/Sunday (f = true).
   - [reuse skill: free-shipping-on-weekend | when: f = true | provides: Free shipping]
4. Else, apply "No promotion".

## Verification
- Confirm a = true for "Double points".
- Validate d and e as true for "CNY 20 off".
- Ensure f = true to trigger the weekend promotion reuse.
- Default to "No promotion" if no conditions are met.

## Constraints / Guardrails
- Only applies "Double points" for first orders.
- "CNY 20 off" requires both d and e to be true.
- Weekend promotion reuse assumes f is correctly evaluated.
- Does not conflict with other promotions.

## Output
"Double points", "CNY 20 off", "Free shipping", or "No promotion" based on order conditions.
