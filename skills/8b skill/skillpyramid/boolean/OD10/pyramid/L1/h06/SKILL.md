---
name: od-od10-h06
description: |
  Determines promotion using sequential-condition-evaluator for ordered condition checks with default fallback
---

# Promotion Determination for Instance H06

## Purpose
Apply promotion based on ordered condition checks using the sequential-condition-evaluator skill.

## When to Use
- For order promotions requiring sequential condition evaluation
- When multiple condition combinations are possible
- When a default promotion is needed for unmatched cases

## Inputs / Expected Context
- Order facts: a (first order), b (member), c (app order), d (subtotal ≥200), e (store-brand), f (weekend)
- Three ordered conditions: (a and d), (b and e), (c and f)
- Default promotion: "No promotion"

## Workflow
1. [reuse skill: sequential-condition-evaluator | when: conditions (a and d), (b and e), (c and f) | provides: promotion decision]
2. Use the evaluator's output as the final promotion label

## Verification
- Confirm the evaluator processes conditions in the specified order
- Validate the default promotion is used when all conditions fail
- Ensure the promotion matches the first true condition's result

## Constraints / Guardrails
- Conditions must use distinct facts (a-f)
- Condition order is critical for correct evaluation
- Cannot handle overlapping fact usage between conditions

## Output
The promotion label determined by the first true condition or the default
