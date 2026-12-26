---
name: od-od01-h05
description: |
  Determines the "CNY 20 off" promotion by reusing the cny-20-off-promotion-condition-check skill for condition evaluation.
---

# CNY 20 Off Promotion Check (Reused)

## Purpose
Applies the "CNY 20 off" promotion by delegating condition evaluation to the cny-20-off-promotion-condition-check skill, ensuring consistent condition order (e → d → f) for promotion eligibility.

## When to Use
- When the promotion logic for "CNY 20 off" is already handled by the canonical condition-check skill.
- When the instance-specific condition order (e, d, f) must be preserved through reuse.

## Inputs / Expected Context
- Order facts: `e` (store-brand item), `d` (subtotal ≥ CNY 200), `f` (Saturday/Sunday).
- Condition evaluation order: `e` (first), then `d`, then `f`.

## Workflow
1. [reuse skill: cny-20-off-promotion-condition-check | when: conditions e/d/f are evaluated | provides: promotion outcome]
2. Return the result from the reused skill.

## Verification
- Confirm "CNY 20 off" is applied when conditions e/d/f are met in the correct order.
- Ensure "No promotion" is selected when all conditions are false.

## Constraints / Guardrails
- Relies on the cny-20-off-promotion-condition-check skill's fixed condition order (e → d → f).
- Does not handle condition combinations outside the merged skill's scope.

## Output
- "CNY 20 off" if any of the conditions (e, d, f) is true and evaluated first.
- "No promotion" if all conditions are false.
