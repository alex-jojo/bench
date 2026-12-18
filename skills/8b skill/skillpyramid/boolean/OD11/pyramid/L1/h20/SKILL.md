---
name: od-od11-h20
description: |
  Determines promotion based on condition evaluation using shared logic
---

## Skill: 
Determines promotion based on condition evaluation using shared logic

## Purpose
Applies promotion rules by evaluating ordered conditions and defaulting to "No promotion" when no conditions are met.

## When to Use
When selecting promotions based on ordered conditions (a-f) and a default fallback.

## Inputs / Expected Context
- Conditions a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (Saturday)
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
[reuse skill: condition-evaluation-logic | when: conditions a-f are evaluated | provides: promotion selection]
1. Delegate condition evaluation to the shared condition-evaluation-logic skill
2. Return the promotion label determined by the first true condition or "No promotion" default

## Verification
Confirm the reused condition-evaluation-logic skill correctly determines the promotion based on the first true condition or defaults. Validate that the output matches expected promotion labels.

## Constraints / Guardrails
- Conditions must use all six facts (a-f) exactly once
- Evaluation order is strictly sequential
- Default "No promotion" only applies when all conditions are false
- Promotion-specific logic must be handled separately

## Output
The promotion label based on the first true condition or "No promotion" as default
