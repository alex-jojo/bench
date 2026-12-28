---
name: OD-od11-h12
description: |
  Determines the correct promotion based on order conditions, delegating to reusable rules for "CNY 20 off" when applicable.
---

# OD-od11-h12: Promotion Decision Logic

## Purpose
Applies the correct promotion based on order conditions, delegating to reusable rules for "CNY 20 off" when applicable.

## When to Use
- When evaluating promotions for orders with specific facts (a, b, c, d, e, f)
- When the "CNY 20 off" promotion applies to orders with subtotal ≥ CNY 200 and store-brand items

## Inputs / Expected Context
- a: First order (true/false)
- b: Membership status (true/false)
- c: Ordered via app (true/false)
- d: Subtotal ≥ CNY 200 (true/false)
- e: Store-brand item (true/false)
- f: Saturday/Sunday (true/false)

## Workflow
1. Check if `a` (first order) is true. If yes, apply "Double points" promotion.
2. Check if `b` (membership) is true. If yes, apply "Double points" promotion.
3. [reuse skill: cny-20-off-store-brand | when: d and e | provides: CNY 20 off]
4. If none of the above conditions are true, apply "No promotion".

## Verification
- Confirm the order meets the criteria for each condition.
- Ensure the "CNY 20 off" promotion is only applied when both `d` and `e` are true.

## Constraints / Guardrails
- Does not override higher-priority promotions (e.g., "Double points" for members).
- Only applies the "CNY 20 off" promotion when both `d` and `e` are true.
- Prior orders invalidate membership status (b) if the customer is a "regular customer".

## Output
Applies the correct promotion based on the order's facts and conditions.
