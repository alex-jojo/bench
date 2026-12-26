---
name: od-od01-h14
description: |
  Determines promotion by reusing the CNY 20 off condition evaluation logic for weekend orders (f).
---

# Promotion Evaluation for Weekend Orders

## Purpose
Applies the "CNY 20 off" promotion when the order was placed on a weekend (f), using the shared condition logic from the cny-20-off-promotion-condition-check skill.

## When to Use
- When evaluating promotions for orders placed on weekends (f).
- When the first true condition among the shared promotion logic (e, d, f) determines the promotion.

## Inputs / Expected Context
- Order facts: `f` (Saturday/Sunday).
- Condition evaluation order: `e`, `d`, `f` (from cny-20-off-promotion-condition-check).

## Workflow
1. [reuse skill: cny-20-off-promotion-condition-check | when: f (weekend) | provides: promotion logic]
2. If the reused skill returns "CNY 20 off", apply it.
3. If all conditions are false, default to "No promotion".

## Verification
- Confirm "CNY 20 off" is applied when weekend (f) is true and conditions are met.
- Ensure "No promotion" is selected when all conditions are false.

## Constraints / Guardrails
- Relies on the cny-20-off-promotion-condition-check skill's condition order (e → d → f).
- Ignores app usage (c) as it is not part of the merged promotion logic.

## Output
- "CNY 20 off" if weekend (f) is true and conditions are met.
- "No promotion" if all conditions are false.
