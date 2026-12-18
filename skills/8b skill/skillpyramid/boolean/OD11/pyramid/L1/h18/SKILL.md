---
name: od-od11-h18
description: |
  Determines promotion by reusing condition evaluation logic to select the first true condition or default to "No promotion"
---

# Promotion Decision Logic

## Purpose
Selects the applicable promotion by reusing the shared condition evaluation framework to determine the first true condition or default to "No promotion".

## When to Use
When evaluating promotions based on ordered conditions (a-f) and a default fallback, leveraging a shared evaluation framework.

## Inputs / Expected Context
- Conditions a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (Saturday)
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
1. [reuse skill: condition-evaluation-logic | when: conditions a-f are evaluated | provides: promotion label]
2. Return the promotion label from the shared evaluation result

## Verification
Confirm the promotion label matches the first true condition from the shared evaluation logic. Validate default behavior when all conditions are false.

## Constraints / Guardrails
- Conditions must use all six facts (a-f) exactly once
- Evaluation order is strictly sequential
- Default "No promotion" only applies when all conditions are false
- Promotion-specific logic is handled by the shared evaluation framework

## Output
The promotion label based on the first true condition or "No promotion" as default
