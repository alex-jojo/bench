---
name: od-od10-h09
description: |
  Determines promotion using sequential condition evaluation with default fallback
---

# Promotion Decision for Instance H09

## Purpose
Apply promotion based on ordered condition checks using a reusable evaluation framework

## When to Use
- When promotions depend on sequential condition evaluation
- When default behavior is required for unmatched condition combinations

## Inputs / Expected Context
- Three ordered conditions (each using distinct facts a-f)
- A default promotion value ("No promotion")
- The current state of facts (a-f) for the order

## Workflow
[reuse skill: sequential-condition-evaluator | when: conditions are evaluated in order | provides: promotion decision]
1. Pass conditions and default value to the sequential condition evaluator
2. Receive promotion label from evaluator

## Verification
- Confirm conditions are evaluated in specified order
- Validate default applies when all conditions fail
- Ensure promotion matches first true condition

## Constraints / Guardrails
- Conditions must use distinct facts (a-f)
- Default must be specified for all possible fact combinations
- Cannot handle conditions with overlapping fact usage

## Output
Promotion label determined by first true condition or default
