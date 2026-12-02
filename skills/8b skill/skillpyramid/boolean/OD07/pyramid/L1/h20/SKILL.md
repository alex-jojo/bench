---
name: OD-od07-h20
description: |
  Applies "CNY 20 off" promotion when conditions meet the shared evaluation criteria, prioritizing subtotal thresholds.
---

# Promotion Decision for Subtotal ≥ CNY 200

## Purpose
Applies "CNY 20 off" promotion when conditions meet the shared evaluation criteria, prioritizing subtotal thresholds.

## When to Use
When resolving promotions for orders meeting subtotal ≥ CNY 200 (condition d) with store-brand item status (e) false.

## Inputs / Expected Context
- Condition facts a (first order), b (membership), c (app), d (subtotal ≥200), e (store-brand), f (weekend)
- Evaluation order of conditions (a → b → c → d → e → f)

## Workflow
1. [reuse skill: Condition-Evaluation-Order | when: conditions a-f are checked | provides: first true condition]
2. If the first true condition is d (subtotal ≥200) and e (store-brand) is false, apply "CNY 20 off"
3. Default to "No promotion" if all conditions fail

## Verification
- Confirm "CNY 20 off" is applied when d is true and e is false
- Validate shared evaluation logic takes precedence over local overrides

## Constraints / Guardrails
- Cannot modify condition evaluation order from the shared skill
- Requires accurate condition truth values from input context
- Cannot override promotion selection beyond shared logic

## Output
Promotion label determined by shared condition evaluation, defaulting to "No promotion" if no conditions apply
