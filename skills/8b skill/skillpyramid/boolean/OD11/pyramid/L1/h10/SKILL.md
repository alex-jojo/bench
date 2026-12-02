---
name: od-od11-h10
description: |
  Handles promotion selection when all conditions fail, defaulting to "No promotion" based on the condition-order-prioritization-schema.
---

# OD-od11-h10 Promotion Evaluation

## Purpose
Determines the promotion label when all prioritized conditions are false, applying the default "No promotion" fallback.

## When to Use
- All three prioritized conditions are false
- The default promotion is required as the final fallback
- The instance meets the schema's input constraints (facts a-f)

## Inputs / Expected Context
- Observations: a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (weekend)
- Condition order: a > b > c > d > e > f (or other fixed sequence)
- Promotion mapping: a → "Double points", d → "CNY 20 off", f → "Free shipping"
- Default promotion: "No promotion"

## Workflow
1. [reuse skill: condition-order-prioritization-schema | when: conditions evaluated | provides: promotion selection]
2. If all conditions are false, apply default "No promotion"
3. Validate against feedback to confirm default selection

## Verification
- Confirm "No promotion" is selected when all conditions are false
- Ensure schema's default logic applies consistently
- Check condition order consistency with other instances

## Constraints / Guardrails
- Conditions must use all six facts exactly once
- Default must be distinct from condition mappings
- Schema's condition order determines outcome

## Output
Promotion label: "No promotion" (default fallback)
