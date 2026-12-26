---
name: od-od01-h01
description: |
  Determines the promotion based on order conditions, reusing the cny-20-off-promotion-condition-check skill for applicable scenarios.
---

# Promotion Decision Logic

## Purpose
Evaluates order conditions to select the correct promotion, reusing the cny-20-off-promotion-condition-check skill for applicable scenarios.

## When to Use
- When determining promotions for orders with specific conditions (first order, app usage, membership, subtotal, store-brand items, or weekend orders).
- When the first true condition among (a OR c), (b OR d), or (e OR f) determines the promotion.

## Inputs / Expected Context
- Order facts: `a` (first order), `b` (member), `c` (app), `d` (subtotal ≥ CNY 200), `e` (store-brand item), `f` (weekend).
- Condition evaluation order: `a OR c`, `b OR d`, then `e`, `d`, `f`.

## Workflow
1. Check if `a OR c` is true. If yes, apply "Double points".
2. If `a OR c` is false, check if `b OR d` is true. If yes, apply "Double points".
3. If both `a OR c` and `b OR d` are false, invoke [reuse skill: cny-20-off-promotion-condition-check | when: e, d, f | provides: CNY 20 off promotion check].
4. If all conditions fail, default to "No promotion".

## Verification
- Confirm "Double points" is applied when `a OR c` or `b OR d` is true.
- Ensure "CNY 20 off" is triggered via the cny-20-off-promotion-condition-check skill when e, d, or f is true and evaluated first.
- Validate "No promotion" when all conditions are false.

## Constraints / Guardrails
- Prioritizes "Double points" for app usage (c) or member status (b).
- Relies on the cny-20-off-promotion-condition-check skill for store-brand, subtotal, or weekend conditions.
- Does not handle combinations outside the specified condition order.

## Output
- "Double points" if `a OR c` or `b OR d` is true.
- "CNY 20 off" if e, d, or f is true and evaluated first.
- "No promotion" if all conditions are false.
