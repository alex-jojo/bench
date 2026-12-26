---
name: od-od01-h09
description: |
  Determines promotion for first-time members with app usage, reusing CNY 20 off condition check for store-brand, subtotal, or weekend eligibility.
---

# Double Points Promotion Check

## Purpose
Applies "Double points" promotion when a customer has no prior orders (`a`) and is a member (`b`), using `cny-20-off-promotion-condition-check` for store-brand item (`e`), subtotal ≥ CNY 200 (`d`), or weekend order (`f`) checks. Defaults to "No promotion" if all conditions fail.

## When to Use
- When evaluating promotions for first-time members (`a` and `b`) who place orders via the app (`c`).
- When store-brand items (`e`), subtotal thresholds (`d`), or weekend orders (`f`) need to be checked for overlapping promotions.

## Inputs / Expected Context
- Order facts: `a` (first order), `b` (member), `c` (app), `e` (store-brand item), `d` (subtotal ≥ CNY 200), `f` (Saturday/Sunday).
- Condition evaluation order: `a`, `b`, then `cny-20-off-promotion-condition-check` (e → d → f).

## Workflow
1. Check if `a` (first order) is true. If yes, proceed to step 2.
2. Check if `b` (member) is true. If yes, apply "Double points" promotion.
3. If `a` and `b` are false, reuse `[reuse skill: cny-20-off-promotion-condition-check | when: e | provides: CNY 20 off]` to evaluate store-brand item (e), subtotal ≥ CNY 200 (d), or weekend order (f) conditions.
4. If all conditions fail, default to "No promotion".

## Verification
- Confirm "Double points" is applied when `a` and `b` are true.
- Ensure `cny-20-off-promotion-condition-check` handles store-brand, subtotal, or weekend conditions when `a` and `b` are false.
- Validate "No promotion" is selected when all conditions are false.

## Constraints / Guardrails
- Prioritizes `a` and `b` over condition checks.
- Reuses `cny-20-off-promotion-condition-check` only for `e`, `d`, or `f` conditions.
- Does not handle combinations involving other promotions or overrides.

## Output
- "Double points" if `a` and `b` are true.
- "CNY 20 off" if any of `e`, `d`, or `f` is true and evaluated first.
- "No promotion" if all conditions are false.
