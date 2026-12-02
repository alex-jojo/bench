---
name: od-od01-h02
description: |
  Applies the "CNY 20 off" promotion when the order includes a store-brand item (e), using the cny-20-off-promotion-condition-check skill for condition evaluation.
---

# Store-Brand Item Promotion Check

## Purpose
Applies the "CNY 20 off" promotion when the order includes a store-brand item (fact e), using the cny-20-off-promotion-condition-check skill to evaluate promotion eligibility.

## When to Use
- When evaluating promotions for orders containing store-brand items (e).
- When the first true condition among e, d (subtotal ≥ CNY 200), or f (weekend) determines the promotion.

## Inputs / Expected Context
- Order facts: `e` (store-brand item), `d` (subtotal ≥ CNY 200), `f` (Saturday/Sunday).
- Condition evaluation order: `e` (first), then `d`, then `f`.

## Workflow
1. Check if `e` (store-brand item) is true.
2. [reuse skill: cny-20-off-promotion-condition-check | when: e is true | provides: condition evaluation]
   - The condition-check skill evaluates e → d → f sequence and returns "CNY 20 off" if any condition is met in order.

## Verification
- Confirm "CNY 20 off" is applied when e is true and no higher-priority condition overrides it.
- Ensure the condition-check skill's full condition logic is used for consistent promotion evaluation.

## Constraints / Guardrails
- Relies on the cny-20-off-promotion-condition-check skill for condition evaluation.
- Does not handle condition order overrides outside the defined sequence.

## Output
- "CNY 20 off" if e is true and the condition-check skill returns a valid promotion.
- "No promotion" if e is false or overridden by higher-priority conditions.
