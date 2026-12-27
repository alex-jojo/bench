---
name: OD-od10-h01
description: |
  A high-level skill for condition-based promotion determination with sequential evaluation logic, delegating to a lower-level condition evaluator.
---

# Condition-based Promotion Hierarchy with Sequential Evaluation

## Purpose
A framework for evaluating three distinct conditions in sequence to determine applicable promotions, with a default fallback when no conditions are met. Delegates logic to a lower-level condition evaluator.

## When to Use
- When promotions are determined by evaluating three sequential conditions
- When each condition uses two distinct facts with AND logic
- When all six facts (a, b, c, d, e, f) must be used exactly once across conditions

## Inputs / Expected Context
- Three conditions, each combining two unique facts with AND logic
- A default promotion value
- The six facts (a, b, c, d, e, f) used exactly once across conditions

## Workflow
[reuse skill: sequential-condition-evaluator | when: three conditions with AND logic and six facts | provides: promotion based on first true condition]
  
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
