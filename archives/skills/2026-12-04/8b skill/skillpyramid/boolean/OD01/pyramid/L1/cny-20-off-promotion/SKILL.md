---
name: cny-20-off-promotion
description: |
  Applies "CNY 20 off" promotion using a reusable condition evaluation skill for store-brand items, subtotal thresholds, or weekend orders.
---

# CNY 20 Off Promotion Check

## Purpose
Applies the "CNY 20 off" promotion by delegating condition evaluation to a reusable skill. Returns "CNY 20 off" if any condition (e, d, f) is met in sequence, otherwise "No promotion".

## When to Use
- When evaluating promotions for orders with store-brand items (e), subtotal ≥ CNY 200 (d), or placed on weekends (f).
- When condition evaluation logic is abstracted to a dedicated skill.

## Inputs / Expected Context
- Order facts: `e` (store-brand item), `d` (subtotal ≥ CNY 200), `f` (Saturday/Sunday).
- Condition evaluation order: `e` → `d` → `f`.

## Workflow
1. [reuse skill: cny-20-off-promotion-condition-check | when: e,d,f | provides: promotion eligibility]
2. Return the result from the condition evaluation skill.

## Verification
- Confirm "CNY 20 off" is applied when any of the three conditions (e, d, f) is true and evaluated first.
- Ensure "No promotion" is selected when all conditions are false.

## Constraints / Guardrails
- Condition order (`e`, `d`, `f`) is fixed and enforced by the reused skill.
- Does not handle combinations with other conditions (e.g., membership, app usage) or overrides.

## Output
- "CNY 20 off" if any condition (e, d, f) is true and evaluated first.
- "No promotion" if all conditions are false.
