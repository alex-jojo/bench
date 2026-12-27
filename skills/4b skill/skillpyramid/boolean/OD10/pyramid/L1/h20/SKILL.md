---
name: OD-od10-h20
description: |
  Evaluates three sequential conditions to determine promotions, delegating to the sequential-condition-evaluator skill.
---

# OD-od10-h20

## Purpose
Evaluates three sequential conditions with AND logic to determine promotions, using all six facts exactly once.

## When to Use
- When promotions depend on evaluating three sequential conditions with AND logic
- When each condition uses two distinct facts
- When all six facts must be used exactly once across conditions

## Inputs / Expected Context
- Three conditions, each combining two unique facts with AND logic
- A default promotion value
- The six facts (a, b, c, d, e, f) used exactly once across conditions

## Workflow
[reuse skill: sequential-condition-evaluator | when: a and not b, not c and not d, e or f | provides: promotion decision]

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
