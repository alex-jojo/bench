---
name: od-od01-h15
description: |
  Evaluates promotion eligibility for weekend orders (f) by reusing the CNY 20 off condition check logic. Rules out "Double points" based on feedback.
---

# Weekend Order Promotion Check

## Purpose
Determines promotion eligibility for orders placed on weekends (f) by reusing the CNY 20 off condition check logic. Rules out "Double points" based on feedback.

## When to Use
- When evaluating promotions for orders placed on Saturday/Sunday (f).
- When the "Double points" label has been ruled out by feedback.

## Inputs / Expected Context
- Order facts: `e` (store-brand item), `d` (subtotal ≥ CNY 200), `f` (Saturday/Sunday).
- Condition evaluation order: `e` → `d` → `f` (from cny-20-off-promotion-condition-check).

## Workflow
1. [reuse skill: cny-20-off-promotion-condition-check | when: e, d, f | provides: promotion outcome]
2. If the promotion is not "Double points" (as confirmed by feedback), return the result from cny-20-off-promotion-condition-check.
3. If all conditions fail, default to "No promotion".

## Verification
- Confirm "CNY 20 off" is applied when `f` is true and other conditions fail.
- Ensure "No promotion" is selected when all conditions are false.

## Constraints / Guardrails
- Explicitly rules out "Double points" due to prior feedback.
- Relies on cny-20-off-promotion-condition-check for condition evaluation.

## Output
- "CNY 20 off" if `f` is true and other conditions fail.
- "No promotion" if all conditions are false.
