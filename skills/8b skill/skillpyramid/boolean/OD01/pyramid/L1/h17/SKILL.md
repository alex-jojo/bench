---
name: od-od01-h17
description: |
  Determines "CNY 20 off" promotion eligibility by checking order conditions and delegating to the CNY 20 off condition evaluation skill.
---

# CNY 20 Off Promotion Check (Legacy)

## Purpose
Applies the "CNY 20 off" promotion when the merchandise subtotal (fact d) is ≥ CNY 200 and all other conditions (a, b, c, e, f) are false. Delegates to the cny-20-off-promotion-condition-check skill for condition evaluation.

## When to Use
- When evaluating promotions for orders with a subtotal ≥ CNY 200 (fact d).
- When all other conditions (a, b, c, e, f) are explicitly false.

## Inputs / Expected Context
- Order facts: `a` (first order), `b` (membership), `c` (app channel), `d` (subtotal ≥ CNY 200), `e` (store-brand item), `f` (weekend).
- Condition evaluation order: `e` → `d` → `f` (via cny-20-off-promotion-condition-check).

## Workflow
1. Check if `a`, `b`, and `c` are false. If any is true, return "No promotion".
2. [reuse skill: cny-20-off-promotion-condition-check | when: e, d, f are evaluated in order | provides: promotion outcome]
3. If the reuse returns "CNY 20 off", apply the promotion.
4. If the reuse returns "No promotion", default to no discount.

## Verification
- Confirm "CNY 20 off" is applied when fact d is true and all other conditions (a, b, c, e, f) are false.
- Ensure delegation to cny-20-off-promotion-condition-check handles condition order and defaults.

## Constraints / Guardrails
- Only valid when fact d is true and all other conditions (a, b, c, e, f) are explicitly false.
- Relies on cny-20-off-promotion-condition-check for condition order and logic.

## Output
- "CNY 20 off" if fact d is true and all other conditions (a, b, c, e, f) are false.
- "No promotion" if any of a, b, c are true or all conditions (e, d, f) are false.
