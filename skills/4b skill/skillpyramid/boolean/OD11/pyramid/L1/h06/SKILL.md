---
name: OD-od11-h06
description: |
  Determines the correct promotion based on order conditions, leveraging reusable rules for specific promotions.
---

# OD-od11-h06: Promotion Decision for First Orders

## Purpose
Applies the correct promotion based on order conditions, leveraging reusable rules for specific promotions.

## When to Use
- When the order is a first order (a = true) and the customer is a member (b = true)
- Or when other conditions (d, e, f) apply and higher-priority rules are not met

## Inputs / Expected Context
- a: First order flag
- b: Membership status
- d: Subtotal ≥ CNY 200
- e: Store-brand item included
- f: Order placed on Saturday/Sunday

## Workflow
1. Check if `a AND b` is true. If so, apply "Double points" promotion.
2. Else, check if `d AND e` is true. If so, [reuse skill: cny-20-off-store-brand | when: d and e | provides: CNY 20 off].
3. Else, check if `f` is true. If so, apply "Free shipping".
4. Else, apply "No promotion".

## Verification
- Confirm the order meets the conditions for the applied promotion.
- Validate that higher-priority conditions (like a AND b) are checked first.

## Constraints / Guardrails
- Prioritizes earlier conditions over later ones.
- Delegates to `cny-20-off-store-brand` only when `d AND e` are true and higher-priority rules are not met.

## Output
"Double points", "CNY 20 off", "Free shipping", or "No promotion" based on order conditions.
