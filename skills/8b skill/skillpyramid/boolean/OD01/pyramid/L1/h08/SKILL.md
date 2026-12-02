---
name: od-od01-h08
description: |
  Determines promotion by reusing CNY-20-off-promotion-condition-check for store-brand items, subtotal thresholds, or weekend orders.
---

## Purpose
Applies the "CNY 20 off" promotion through a reusable skill when store-brand items (e), subtotal ≥ CNY 200 (d), or weekend orders (f) meet the first true condition in evaluation. Defaults to "No promotion" if all conditions fail.

## When to Use
- For orders involving store-brand items (e), subtotal ≥ CNY 200 (d), or placed on weekends (f).
- When the first valid condition among these facts determines the promotion.

## Inputs / Expected Context
- Order facts: `e` (store-brand item), `d` (subtotal ≥ CNY 200), `f` (Saturday/Sunday).
- Condition evaluation order: `e` (first), then `d`, then `f`.

## Workflow
1. [reuse skill: cny-20-off-promotion-condition-check | when: e, d, f | provides: promotion result]
2. Return the result from the cny-20-off-promotion-condition-check skill.

## Verification
- Confirm "CNY 20 off" is applied when any of the three conditions (e, d, f) are true and evaluated first.
- Ensure "No promotion" is selected when all conditions are false.

## Constraints / Guardrails
- The condition order (`e`, `d`, `f`) is fixed as per the shared atomic skill.
- Does not handle combinations like `b OR d` or `a AND c` (covered in other skills).

## Output
- "CNY 20 off" if any of the conditions (e, d, f) is true and evaluated first.
- "No promotion" if all conditions are false.
