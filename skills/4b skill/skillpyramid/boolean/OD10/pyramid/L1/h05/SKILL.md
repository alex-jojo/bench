---
name: od-od10-h05
description: |
  Applies promotion based on sequential condition evaluation using the shared condition-based promotion hierarchy
---

# OD-OD10-H05

## Purpose
Applies the correct promotion based on sequential condition evaluation using the shared condition-based promotion hierarchy

## When to Use
- When promotions depend on evaluating three sequential conditions with AND logic
- When each condition uses two distinct facts
- When all six facts (a, b, c, d, e, f) must be used exactly once across conditions

## Inputs / Expected Context
- Three conditions, each combining two unique facts with AND logic
- A default promotion value
- The six facts (a, b, c, d, e, f) used exactly once across conditions

## Workflow
[reuse skill: sequential-condition-evaluator | when: a and b | provides: condition 1]
[reuse skill: sequential-condition-evaluator | when: c and d | provides: condition 2]
[reuse skill: sequential-condition-evaluator | when: e and f | provides: condition 3]
[reuse skill: sequential-condition-evaluator | when: none | provides: default promotion]

## Verification
- Confirm the first true condition in the sequence
- Validate that all six facts are used exactly once
- Ensure conditions are evaluated in the specified order
- Ensure the correct promotion is applied based on the first true condition

## Constraints / Guardrails
- Conditions must use two distinct facts each with AND logic
- All six facts must be used exactly once across conditions
- Conditions must be evaluated in the specified order
- Default promotion applies only when all conditions are false

## Output
The promotion applied based on the first true condition in the sequence, or the default promotion if none are true.
