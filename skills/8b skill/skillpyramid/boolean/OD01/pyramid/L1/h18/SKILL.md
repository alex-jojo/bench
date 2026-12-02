---
name: od-od01-h18
description: |
  Evaluates promotion eligibility using the CNY 20 off promotion condition check logic, preserving condition order and default behavior from the shared skill.
---

# Order Promotion Evaluation

## Purpose
Determines the applicable promotion for an order by evaluating conditions against the CNY 20 off promotion condition check logic, preserving condition order and default behavior.

## When to Use
- When assessing promotions for orders with store-brand items (e), subtotal ≥ CNY 200 (d), or placed on weekends (f).
- When the first true condition among these facts determines the promotion.

## Inputs / Expected Context
- Order facts: `e` (store-brand item), `d` (subtotal ≥ CNY 200), `f` (Saturday/Sunday).
- Condition evaluation order: `e` (first), then `d`, then `f`.

## Workflow
1. [reuse skill: cny-20-off-promotion-condition-check | when: e, d, f | provides: promotion outcome]
2. Return the promotion label from the condition check as the final decision.

## Verification
- Confirm the promotion outcome matches the CNY 20 off promotion condition check logic when conditions e, d, or f are true.
- Ensure "No promotion" is selected when all conditions are false.

## Constraints / Guardrails
- Relies on the cny-20-off-promotion-condition-check skill's fixed condition order (e → d → f).
- Does not handle combinations with other conditions (e.g., membership, app usage) or overrides.

## Output
- Promotion label from CNY 20 off promotion condition check logic.
