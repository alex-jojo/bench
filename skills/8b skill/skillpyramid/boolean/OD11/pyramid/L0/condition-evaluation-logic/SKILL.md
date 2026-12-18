---
name: sequential-condition-checker
description: |
  Evaluates six conditions in sequence and returns the first true result or default value
---

# Sequential Condition Checker

## Purpose
Performs ordered truth-checking of six conditions (a-f) and returns the first true result or a default value.

## When to Use
When evaluating conditions in a strict sequence where the first true condition determines the outcome.

## Inputs / Expected Context
- Conditions a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (Saturday)
- Default value for when all conditions are false

## Workflow
1. Evaluate condition a - if true, return result
2. If a is false, evaluate condition b - if true, return result
3. If b is false, evaluate condition c - if true, return result
4. If c is false, evaluate condition d - if true, return result
5. If d is false, evaluate condition e - if true, return result
6. If e is false, evaluate condition f - if true, return result
7. If all conditions are false, return default value

[reuse skill: sequential-condition-checker | when: conditions a-f are evaluated | provides: ordered truth-checking]

## Verification
Confirm the first true condition in the evaluation sequence determines the outcome. Validate default behavior when all conditions are false.

## Constraints / Guardrails
- Conditions must use all six facts (a-f) exactly once
- Evaluation order is strictly sequential
- Default value only applies when all conditions are false
- Must be used in conjunction with promotion-specific logic

## Output
The result of the first true condition or the default value
