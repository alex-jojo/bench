---
name: od-od11-h14
description: |
  Applies promotion based on condition evaluation logic from shared skill
---

# Promotion Application Logic

## Purpose
Determines the applicable promotion by reusing the shared condition evaluation framework to check ordered conditions and apply the first true promotion, defaulting to "No promotion" when none are met.

## When to Use
When selecting promotions based on ordered conditions (a-f) and a default fallback, leveraging shared evaluation logic.

## Inputs / Expected Context
- Conditions a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (Saturday)
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
1. [reuse skill: condition-evaluation-logic | when: conditions a-f are evaluated | provides: promotion label]
2. Return the promotion label determined by the shared condition evaluation logic

## Verification
Confirm the shared condition evaluation logic determines the promotion label correctly. Validate default behavior when all conditions are false.

## Constraints / Guardrails
- Must use the shared condition-evaluation-logic skill
- Evaluation order is strictly sequential as defined in the shared skill
- Default "No promotion" only applies when all conditions are false
- Promotion-specific logic is handled by the shared skill

## Output
The promotion label based on the first true condition or "No promotion" as default
