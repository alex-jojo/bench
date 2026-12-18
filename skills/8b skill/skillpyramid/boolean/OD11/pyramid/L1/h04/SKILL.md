---
name: od-od11-h04
description: |
  Applies promotion selection using shared condition evaluation framework with specific promotion options
---

# Promotion Decision for OD-od11-h04

## Purpose
Applies promotion selection logic using shared condition evaluation framework with specific promotion options.

## When to Use
When determining promotions for orders with conditions d (subtotal ≥200) and default fallback.

## Inputs / Expected Context
- Conditions a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (Saturday)
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
1. [reuse skill: condition-evaluation-logic | when: conditions a-f are true | provides: promotion selection]
2. Use the output promotion label from the evaluation logic

## Verification
Confirm promotion selection follows condition evaluation order and defaults to "No promotion" when conditions are false.

## Constraints / Guardrails
- Requires all six conditions to be evaluated in sequence
- Promotion options must match the skill's specific options
- Evaluation order is strictly enforced by the referenced skill

## Output
The promotion label based on the first true condition or "No promotion" as default
