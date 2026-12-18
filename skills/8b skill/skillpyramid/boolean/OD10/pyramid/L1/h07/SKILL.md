---
name: od-od10-h07
description: |
  Determines promotion by delegating condition evaluation to sequential-condition-evaluator
---

# Promotion Decision for H07

## Purpose
Identify the applicable promotion by leveraging the sequential-condition-evaluator for ordered condition checks.

## When to Use
- When promotions depend on ordered condition checks with a default fallback
- When condition combinations require sequential evaluation

## Inputs / Expected Context
- Three ordered conditions using distinct facts a-f
- A default promotion value ("No promotion")
- Current order facts (a-f) for condition evaluation

## Workflow
[reuse skill: sequential-condition-evaluator | when: "Evaluate conditions in order" | provides: "First true condition promotion"]

## Verification
- Confirm the sequential-condition-evaluator returns "No promotion" when all conditions fail
- Validate the evaluator's output matches the expected promotion logic

## Constraints / Guardrails
- Conditions must be explicitly ordered and use distinct facts
- Default promotion must be specified for all condition combinations
- Cannot handle conditions with overlapping fact usage

## Output
The promotion label determined by sequential-condition-evaluator
