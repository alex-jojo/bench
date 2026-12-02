---
name: od-od01-h16
description: |
  Determines the "CNY 20 off" promotion by reusing the condition evaluation skill, which checks store-brand item (e), subtotal ≥ CNY 200 (d), and weekend order (f) in sequence.
---

# CNY 20 Off Promotion Check (Reused)

## Purpose
Applies the "CNY 20 off" promotion by reusing the condition evaluation skill, which sequentially checks store-brand items (e), subtotal thresholds (d), and weekend orders (f). Defaults to "No promotion" if all conditions are false.

## When to Use
- When evaluating promotions for orders with store-brand items (e), subtotal ≥ CNY 200 (d), or placed on weekends (f).
- When the first true condition among these facts determines the promotion.

## Inputs / Expected Context
- Order facts: `e` (store-brand item), `d` (subtotal ≥ CNY 200), `f` (Saturday/Sunday).
- Condition evaluation order: `e` (first), then `d`, then `f`.

## Workflow
1. [reuse skill: cny-20-off-promotion-condition-check | when: e, d, f | provides: sequential condition evaluation]
2. If none of the conditions are met, default to "No promotion".

## Verification
- Confirm "CNY 20 off" is applied when any of the conditions (e, d, f) are true and evaluated first.
- Ensure "No promotion" is selected when all conditions are false.

## Constraints / Guardrails
- The condition order (`e`, `d`, `f`) is fixed as per the condition evaluation skill.
- Does not handle combinations like `b OR d` or `a AND c` (covered in other skills).

## Output
- "CNY 20 off" if any of the conditions (e, d, f) is true and evaluated first.
- "No promotion" if all conditions are false.
