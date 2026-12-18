---
name: od-od10-h01
description: |
  Determines promotion based on ordered condition evaluation with first true condition triggering application
---

# Promotion Decision Maker

## Purpose
Apply the first true condition from an ordered list of promotion rules, defaulting to "No promotion" if none apply.

## When to Use
- When promotions depend on sequential condition checks
- When multiple conditions could apply but only the first true one matters
- When default behavior is required if no conditions are met

## Inputs / Expected Context
- Three ordered conditions (each using distinct facts a-f)
- A default promotion value
- The current state of facts (a-f) for the order

## Workflow
1. [reuse skill: sequential-condition-evaluator | when: conditions are ordered | provides: promotion decision]
2. Use the first true condition's promotion or default to "No promotion" if all conditions fail

## Verification
- Confirm the first true condition's promotion is applied
- Validate the default is used when all conditions fail
- Ensure conditions are evaluated in the specified order

## Constraints / Guardrails
- Conditions must be explicitly ordered
- Each condition must use distinct facts
- Default must be specified for all condition combinations
- Cannot handle conditions with overlapping fact usage

## Output
The promotion label determined by the first true condition or the default
