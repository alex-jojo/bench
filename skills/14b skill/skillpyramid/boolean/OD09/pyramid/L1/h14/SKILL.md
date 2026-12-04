---
name: od-od09-h14
description: |
  **Skill:** Apply "CNY 20 off" when selected by shared promotion evaluation logic.
---

# Apply CNY 20 Off Promotion

## Purpose
Execute the "CNY 20 off" promotion only when the shared promotion evaluation logic identifies it as the applicable option.

## When to Use
When the shared promotion evaluation logic has determined "CNY 20 off" as the correct promotion to apply, based on order facts.

## Inputs / Expected Context
- Boolean values for facts a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand), f (weekend)

## Workflow
[reuse skill: evaluate-promotion-conditions | when: promotion evaluation | provides: ordered condition checks]
- If the shared promotion evaluation logic returns "CNY 20 off" as the applicable promotion, apply it.
- Otherwise, do not apply this promotion.

## Verification
Confirm the shared promotion evaluation logic correctly identifies "CNY 20 off" as the applicable promotion when the order meets the required conditions.

## Constraints / Guardrails
- This skill only applies "CNY 20 off" if the shared evaluation logic explicitly selects it.
- Does not independently check conditions; relies entirely on the shared promotion evaluation.

## Output
Applies "CNY 20 off" promotion if selected by the shared evaluation logic; otherwise, no action.
