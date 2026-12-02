---
name: od-od01-h04
description: |
  Determines promotion by reusing the cny-20-off-promotion-condition-check skill to evaluate store-brand items (e), subtotal ≥ CNY 200 (d), or weekend orders (f) in sequence.
---

# Promotion Evaluation via Condition Check

## Purpose
Applies the "CNY 20 off" promotion by delegating condition checks to the cny-20-off-promotion-condition-check skill, ensuring consistent evaluation of store-brand items, subtotal thresholds, and weekend orders.

## When to Use
- When evaluating promotions for orders with store-brand items (e), subtotal ≥ CNY 200 (d), or placed on weekends (f).
- When the first true condition among these facts determines the promotion.

## Inputs / Expected Context
- Order facts: `e` (store-brand item), `d` (subtotal ≥ CNY 200), `f` (Saturday/Sunday).
- Condition evaluation order: `e` (first), then `d`, then `f`.

## Workflow
1. [reuse skill: cny-20-off-promotion-condition-check | when: e, d, f | provides: promotion outcome]
2. Return the result from the cny-20-off-promotion-condition-check skill.

## Verification
- Confirm "CNY 20 off" is applied when any of the three conditions (e, d, f) are true and evaluated first.
- Ensure "No promotion" is selected when all conditions are false.

## Constraints / Guardrails
- Relies on the cny-20-off-promotion-condition-check skill's condition order (`e` → `d` → `f`) and output logic.
- Does not handle combinations like `b OR d` or `a AND c` (covered in other skills).

## Output
- "CNY 20 off" if any condition (e, d, f) is true and evaluated first.
- "No promotion" if all conditions are false.
