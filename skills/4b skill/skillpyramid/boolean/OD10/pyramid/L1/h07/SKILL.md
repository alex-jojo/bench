---
name: OD-od10-h07
description: |
  A skill that evaluates three sequential conditions with AND logic to determine promotions, ensuring all six facts are used exactly once, and applies "No promotion" when none are true.
---

# OD-od10-h07

## Purpose
A skill that evaluates three sequential conditions with AND logic to determine promotions, ensuring all six facts are used exactly once, and applies "No promotion" when none are true.

## When to Use
- When promotions depend on evaluating three sequential conditions with AND logic
- When all six facts (a, b, c, d, e, f) must be used exactly once across conditions
- When the default "No promotion" is applied if none of the conditions are true

## Inputs / Expected Context
- Three conditions, each combining two distinct facts with AND logic
- A default promotion value ("No promotion")
- The six facts (a, b, c, d, e, f) used exactly once across conditions

## Workflow
[reuse skill: sequential-condition-evaluator | when: a, b, c, d, e, f used exactly once | provides: promotion determination]
