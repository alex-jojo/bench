---
name: od-od10-h09
description: |
  Determines promotion based on sequential condition evaluation using the sequential-condition-evaluator skill
---

# OD-OD10-H09 Promotion Determiner

## Purpose
Uses the sequential-condition-evaluator skill to determine promotions based on three conditions with AND logic, ensuring all six facts are used exactly once.

## When to Use
- When promotions depend on evaluating three sequential conditions with AND logic
- When all six facts (a, b, c, d, e, f) must be used exactly once across conditions
- When the default promotion is "No promotion" if none of the conditions are met

## Inputs / Expected Context
- Three conditions with AND logic (each using two distinct facts)
- The six facts (a, b, c, d, e, f) used exactly once across conditions
- Default promotion value "No promotion"

## Workflow
[reuse skill: sequential-condition-evaluator | when: three conditions with AND logic | provides: promotion determination using all six facts exactly once]
The sequential-condition-evaluator will evaluate the three conditions in order. If none are met, the default promotion "No promotion" is applied.

## Verification
- Confirm the sequential-condition-evaluator is used with three conditions using AND logic
- Validate all six facts are used exactly once
- Ensure conditions are evaluated in the specified order
- Verify the default promotion is applied when all conditions are false

## Constraints / Guardrails
- Conditions must use two distinct facts each with AND logic
- All six facts must be used exactly once across conditions
- Conditions must be evaluated in the specified order
- Default promotion applies only when all conditions are false

## Output
The promotion applied based on the first true condition in the sequence, or "No promotion" if none are true
