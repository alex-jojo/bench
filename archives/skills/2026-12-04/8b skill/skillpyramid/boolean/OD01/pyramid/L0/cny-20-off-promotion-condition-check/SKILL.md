---
name: cny-20-off-condition-check
description: |
  Evaluates promotion eligibility by sequentially checking store-brand item (e), subtotal ≥ CNY 200 (d), or weekend order (f) conditions.
---

# CNY 20 Off Condition Evaluation

## Purpose
Determines "CNY 20 off" promotion eligibility by evaluating store-brand item (e), subtotal threshold (d), or weekend order (f) in sequence. Returns "CNY 20 off" if any condition is met first, otherwise "No promotion".

## When to Use
- For promotion eligibility checks requiring e → d → f condition order.
- When evaluating orders with store-brand items, subtotal thresholds, or weekend placements.

## Inputs / Expected Context
- Order facts: `e` (store-brand item), `d` (subtotal ≥ CNY 200), `f` (Saturday/Sunday).
- Condition evaluation order: `e` (first), then `d`, then `f`.

## Workflow
1. Check if `e` is true. [reuse skill: cny-20-off-condition-check | when: store-brand item | provides: e condition check]
2. If `e` is false, check if `d` is true. [reuse skill: cny-20-off-condition-check | when: subtotal threshold | provides: d condition check]
3. If both `e` and `d` are false, check if `f` is true. [reuse skill: cny-20-off-condition-check | when: weekend order | provides: f condition check]
4. Return "CNY 20 off" for first true condition, else "No promotion".

## Verification
- Confirm "CNY 20 off" is returned when any condition (e, d, f) is true and evaluated first.
- Ensure "No promotion" is returned when all conditions are false.

## Constraints / Guardrails
- Condition order is fixed as e → d → f.
- Does not handle combinations with other conditions (e.g., membership, app usage) or overrides.

## Output
- "CNY 20 off" if any condition (e, d, f) is true and evaluated first.
- "No promotion" if all conditions are false.
