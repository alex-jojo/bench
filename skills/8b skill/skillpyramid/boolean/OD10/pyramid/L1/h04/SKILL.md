---
name: od-10-h04
description: |
  Determines promotion for first-time orders using sequential condition evaluation
---

# Promotion Selector for First-Time Orders

## Purpose
Apply the correct promotion when a customer places their first order, using sequential condition evaluation.

## When to Use
- When determining promotions for first-time orders (fact a = true)
- When conditions must be evaluated in a specific order
- When the default promotion is "No promotion"

## Inputs / Expected Context
- Fact a (first order) is true
- Three ordered conditions (a, c, e) with distinct facts
- Default promotion value "No promotion"

## Workflow
1. [reuse skill: sequential-condition-evaluator | when: a = true | provides: promotion selection]
2. Evaluate conditions in sequence, applying the first true condition's promotion
3. If all conditions fail, default to "No promotion"

## Verification
- Confirm "Double points" is selected when a = true
- Validate conditions are evaluated in the specified order
- Ensure "No promotion" is used when no conditions are met

## Constraints / Guardrails
- Requires fact a to be true for this skill
- Conditions must use distinct facts a-f
- Cannot handle conditions with overlapping fact usage

## Output
The promotion label determined by the first true condition or the default
