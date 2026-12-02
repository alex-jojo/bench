---
name: od-od01-h20
description: |
  Determines the "CNY 20 off" promotion by evaluating membership status (b) or subtotal threshold (d) first, then delegates to a shared condition check for store-brand items (e), subtotal ≥ CNY 200 (d), or weekend orders (f).
---

# CNY 20 Off Promotion Check (Membership/Total)

## Purpose
Applies the "CNY 20 off" promotion when the customer is a member (fact **b**) or the subtotal meets the CNY 200 threshold (fact **d**) as the first true condition in the evaluation sequence. Defaults to "No promotion" if none apply.

## When to Use
- When evaluating promotions for orders where the customer is a member (b) or the subtotal meets the CNY 200 threshold (d).
- When the first true condition among these facts determines the promotion.

## Inputs / Expected Context
- Order facts: `b` (membership status), `d` (subtotal ≥ CNY 200), `e` (store-brand item), `f` (Saturday/Sunday).
- Condition evaluation order: `b` (first), then `d`.

## Workflow
1. Check if `b` (membership) is true. If yes, apply "CNY 20 off".
2. If `b` is false, check if `d` (subtotal ≥ CNY 200) is true. If yes, apply "CNY 20 off".
3. If both `b` and `d` are false, evaluate conditions via [reuse skill: cny-20-off-promotion-condition-check | when: e, d, f | provides: CNY 20 off conditions].
4. If all conditions are false, default to "No promotion".

## Verification
- Confirm "CNY 20 off" is applied when `b` or `d` is true and evaluated first.
- Ensure "No promotion" is selected when all conditions are false.

## Constraints / Guardrails
- The condition order (`b`, `d`) is specific to this skill and may differ in other contexts.
- Relies on the canonical `cny-20-off-promotion-condition-check` skill for additional conditions (e, f).

## Output
- "CNY 20 off" if `b` or `d` is true and evaluated first.
- "No promotion" if all conditions are false.
