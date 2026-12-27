---
name: od-od10-h14
description: |
  Evaluates promotions using a sequential condition evaluator, ensuring all six facts are used exactly once.
---

# OD-OD10-H14

## Purpose
Delegates promotion determination to a sequential condition evaluator, ensuring all six facts (a, b, c, d, e, f) are used exactly once.

## When to Use
- When promotions depend on evaluating three sequential conditions with AND logic
- When each condition uses two distinct facts
- When all six facts must be used exactly once across conditions

## Inputs / Expected Context
- Three conditions, each combining two unique facts with AND logic
- A default promotion value
- The six facts (a, b, c, d, e, f) used exactly once across conditions

## Workflow
[reuse skill: sequential-condition-evaluator | when: a is true | provides: promotion determination]
The promotion is determined by the first true condition in the sequence, using all six facts exactly once. If no conditions are true, the default promotion is applied.

## Verification
- Confirm the first true condition in the sequence
- Validate that all six facts are used exactly once
- Ensure conditions are evaluated in the specified order

## Constraints / Guardrails
- Conditions must use two distinct facts each with AND logic
- All six facts must be used exactly once across conditions
- Conditions must be evaluated in the specified order
- Default promotion applies only when all conditions are false

## Output
The promotion applied based on the first true condition in the sequence, or the default promotion if none are true.
