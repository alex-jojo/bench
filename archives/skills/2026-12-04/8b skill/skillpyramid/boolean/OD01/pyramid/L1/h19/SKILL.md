---
name: od-od01-h19
description: |
  Evaluates promotion eligibility for store-brand items (e) by reusing the canonical "CNY 20 off" condition check logic. Handles edge cases and overrides.
---

# Store-Brand Item Promotion Check

## Purpose
Determines promotion eligibility for orders containing store-brand items (e) by reusing the canonical "CNY 20 off" condition check logic. Accounts for edge cases where conditions may not align with expected outcomes.

## When to Use
- When evaluating promotions for orders with store-brand items (e).
- When the "CNY 20 off" promotion logic needs to be applied with potential overrides.

## Inputs / Expected Context
- Order facts: `e` (store-brand item), `d` (subtotal ≥ CNY 200), `f` (Saturday/Sunday).
- Condition evaluation order: `e` (first), then `d`, then `f`.

## Workflow
1. [reuse skill: cny-20-off-promotion-condition-check | when: e, d, f | provides: promotion eligibility]
2. If "CNY 20 off" is applied, confirm it meets all condition criteria.
3. If "CNY 20 off" is not applied but `e` is true, investigate potential overrides (e.g., membership status, first-order discounts).

## Verification
- Confirm "CNY 20 off" is applied when `e` is true and no overriding conditions exist.
- Validate edge cases where `e` is true but other promotions (e.g., "Double points") take precedence.

## Constraints / Guardrails
- Relies on the canonical "CNY 20 off" condition check for core evaluation.
- Does not handle complex overrides beyond basic condition checks.

## Output
- "CNY 20 off" if conditions are met.
- "Double points" or other promotions if overriding conditions are detected.
- "No promotion" if all conditions fail.
