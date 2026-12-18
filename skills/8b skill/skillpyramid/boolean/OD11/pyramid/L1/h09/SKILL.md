---
name: od-od11-h09
description: |
  Determines promotion for Instance H09 using shared condition evaluation logic
---

# Promotion Selection for Instance H09

## Purpose
Selects the applicable promotion based on ordered conditions and default logic using a shared evaluation framework.

## When to Use
When applying promotion rules for Instance H09 with specific condition groupings.

## Inputs / Expected Context
- Conditions a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (Saturday)
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
1. [reuse skill: condition-evaluation-logic | when: conditions a-f are evaluated in sequence | provides: condition met]
2. Apply promotion based on the first true condition:
   - If **`a AND c`** is true → "Double points"
   - If **`d OR e`** is true → "CNY 20 off" or "Free shipping"
   - If **`f`** is true → "Free shipping"
   - Default to "No promotion" if no conditions are met

## Verification
Confirm promotion selection matches the first true condition in the evaluation sequence. Validate default behavior when all conditions are false.

## Constraints / Guardrails
- Conditions must use all six facts (a-f) exactly once
- Evaluation order is strictly sequential
- Promotion-specific logic must align with condition groupings
- Default "No promotion" only applies when all conditions are false

## Output
The promotion label based on the first true condition or "No promotion" as default
