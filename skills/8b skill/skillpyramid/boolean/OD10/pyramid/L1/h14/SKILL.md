---
name: od-od10-h14
description: |
  Determine promotion for an order using condition evaluation logic
---

# Determine Promotion for Order

## Purpose
Select the applicable promotion by evaluating ordered conditions and applying the first true condition's promotion.

## When to Use
When selecting a promotion based on a set of ordered conditions and a default fallback for an order.

## Inputs / Expected Context
- Three ordered conditions (each with one or more facts)
- A default promotion label
- A set of facts (a-f) relevant to the conditions

## Workflow
[reuse skill: evaluate-conditions-sequentially | when: conditions need evaluation | provides: promotion selection]

## Verification
- Confirm the first true condition's promotion is applied
- Validate the default is used when all conditions are false

## Constraints / Guardrails
- Conditions must be explicitly ordered
- Each condition must map to a unique promotion
- Default must be specified for all condition combinations

## Output
The promotion label determined by the first true condition or the default
