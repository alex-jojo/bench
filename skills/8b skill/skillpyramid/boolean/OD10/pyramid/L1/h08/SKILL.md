---
name: od-od10-h08
description: |
  Determines promotion by evaluating ordered conditions and applying the first true one, defaulting to "No promotion" if none are met.
---

# Promotion Decision Maker

## Purpose
Select the applicable promotion by sequentially evaluating conditions and applying the first true one, with a fallback to "No promotion".

## When to Use
- When promotions depend on ordered condition checks
- When multiple conditions could apply but only the first true one matters
- When default behavior is required if no conditions are met

## Inputs / Expected Context
- Three ordered conditions using facts a-f (each condition uses distinct facts)
- A default promotion value ("No promotion")
- Current order state containing facts a-f

## Workflow
1. [reuse skill: sequential-condition-evaluator | when: conditions are evaluated | provides: promotion decision]
2. The promotion label is determined by the first true condition or the default

## Verification
- Confirm the first true condition's promotion is applied
- Validate "No promotion" is used when all conditions fail
- Ensure conditions are evaluated in the specified order

## Constraints / Guardrails
- Conditions must be explicitly ordered
- Each condition must use distinct facts a-f
- Default must be specified for all condition combinations
- Cannot handle conditions with overlapping fact usage

## Output
The promotion label determined by the first true condition or the default
