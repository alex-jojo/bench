---
name: od-od10-h20
description: |
  Determines promotion based on ordered condition evaluation with first true condition triggering promotion, defaulting to "No promotion" if none apply
---

# Promotion Decision Maker

## Purpose
Evaluate promotion eligibility by sequentially checking conditions and applying the first true condition's promotion, defaulting to "No promotion" if none are satisfied.

## When to Use
- When promotions depend on ordered condition checks
- When multiple conditions could apply but only the first true one matters
- When default behavior is required if no conditions are met

## Inputs / Expected Context
- Three ordered conditions: (a AND d), (b AND e), (c AND f)
- Default promotion value: "No promotion"
- Current state of facts (a-f) for the order

## Workflow
1. [reuse skill: sequential-condition-evaluator | when: conditions are ordered and mutually exclusive | provides: promotion decision]
2. The evaluator checks conditions in sequence: (a AND d) → (b AND e) → (c AND f)
3. Applies the promotion from the first true condition
4. Defaults to "No promotion" if all conditions fail

## Verification
- Confirm promotion from first true condition (a AND d, b AND e, or c AND f) is applied
- Validate "No promotion" is used when all conditions fail
- Ensure conditions are evaluated in the specified order

## Constraints / Guardrails
- Conditions must be explicitly ordered as (a AND d), (b AND e), (c AND f)
- Each condition uses distinct facts
- Default must be specified as "No promotion"
- Cannot handle conditions with overlapping fact usage

## Output
The promotion label determined by the first true condition or the default
