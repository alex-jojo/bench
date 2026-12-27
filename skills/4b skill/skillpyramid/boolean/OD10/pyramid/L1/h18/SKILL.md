---
name: OD-od10-h18
description: |
  A specific promotion application skill that delegates to the sequential-condition-evaluator framework for condition-based promotion determination.
---

# OD-od10-h18

## Purpose
A specific promotion application skill that delegates to the sequential-condition-evaluator framework for condition-based promotion determination.

## When to Use
- When applying promotions based on sequential condition evaluation
- When the promotion logic follows the three-condition framework with AND logic
- When all six facts (a, b, c, d, e, f) must be used exactly once

## Inputs / Expected Context
- Three conditions with AND logic (each combining two unique facts)
- A default promotion value
- The six facts (a, b, c, d, e, f) used exactly once across conditions

## Workflow
[reuse skill: sequential-condition-evaluator | when: three conditions with AND logic | provides: promotion determination]
1. The sequential-condition-evaluator evaluates the three conditions in order
2. The first true condition applies the corresponding promotion
3. If all conditions are false, the default "No promotion" is applied

## Verification
- Confirm the sequential-condition-evaluator is correctly evaluating the three conditions
- Validate that all six facts are used exactly once
- Ensure conditions are evaluated in the specified order
- Verify the default promotion applies when all conditions are false

## Constraints / Guardrails
- Conditions must use two distinct facts each with AND logic
- All six facts must be used exactly once across conditions
- Conditions must be evaluated in the specified order
- Default promotion applies only when all conditions are false

## Output
The promotion applied based on the first true condition in the sequence, or the default promotion if none are true.
