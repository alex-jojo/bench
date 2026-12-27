---
name: od-od10-h02
description: |
  Applies promotion based on sequential condition evaluation using the shared framework
---

# OD-OD10-H02

## Purpose
Applies promotion based on sequential condition evaluation using the shared framework

## When to Use
- When promotions depend on evaluating three sequential conditions with AND logic
- When all six facts (a, b, c, d, e, f) must be used exactly once across conditions

## Inputs / Expected Context
- Three conditions, each combining two unique facts with AND logic
- A default promotion value
- The six facts (a, b, c, d, e, f) used exactly once across conditions

## Workflow
[reuse skill: sequential-condition-evaluator | when: evaluating promotions | provides: sequential condition evaluation]
The skill delegates promotion determination to the sequential-condition-evaluator framework, which evaluates three conditions in order. The first true condition (e.g., store-brand item + Saturday) triggers the corresponding promotion. If none apply, the default "No promotion" is used.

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
The promotion applied based on the first true condition in the sequence, or the default promotion if none are true
