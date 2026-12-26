---
name: OD-od09-h16
description: |
  Applies "CNY 20 off" promotion when the order meets conditions d (subtotal ≥ CNY 200) and e (store-brand item), after checking higher-priority promotions.
---

# CNY 20 Off Promotion

## Purpose
Applies "CNY 20 off" promotion when the order meets conditions d (subtotal ≥ CNY 200) and e (store-brand item), after checking higher-priority promotions.

## When to Use
When evaluating promotions, check if the "Double points" promotion applies first (via reuse reference), then check if the "CNY 20 off" first condition (a, c, d) is met.

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App order
- d: Subtotal ≥ CNY 200
- e: Store-brand item
- f: Weekend order

## Workflow
1. [reuse skill: double-points-membership-first-condition | when: b = true | provides: Double points promotion]
2. [reuse skill: cny-20-off-first-condition | when: a = true, c = true, d = true | provides: CNY 20 off promotion]
3. If the above is not met, evaluate subsequent conditions.

## Verification
Confirm the promotion is "CNY 20 off" by checking:
- a = true, c = true, d = true (from cny-20-off-first-condition)
- "Double points" promotion did not apply (b = false or not first condition)

## Constraints / Guardrails
- Only applies after higher-priority promotions (e.g., "Double points") have been ruled out
- Does not apply if other conditions are evaluated first
- Requires a, c, and d to be true for the first condition

## Output
"CNY 20 off" promotion applies when the order meets a (first order), c (app), and d (subtotal ≥ CNY 200), after higher-priority promotions have been ruled out.
