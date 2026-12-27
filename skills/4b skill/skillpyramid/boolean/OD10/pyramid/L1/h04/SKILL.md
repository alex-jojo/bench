---
name: od-od10-h04
description: |
  Determines promotion based on sequential condition evaluation using a shared framework
---

# OD-OD10-H04

## Purpose
Applies promotion based on sequential condition evaluation using a shared framework that ensures all six facts are used exactly once

## When to Use
- When promotions depend on sequential condition evaluation
- When all six facts (a, b, c, d, e, f) must be used exactly once
- When conditions use AND logic with distinct facts

## Inputs / Expected Context
- Three conditions with AND logic using distinct facts
- A default promotion value
- The six facts (a, b, c, d, e, f) used exactly once across conditions

## Workflow
[reuse skill: sequential-condition-evaluator | when: a, b, c, d, e, f used exactly once | provides: sequential condition evaluation with AND logic]
1. Evaluate condition 1: Check if the combined facts are true
2. If condition 1 is true, apply the corresponding promotion
3. If condition 1 is false, evaluate condition 2
4. If condition 2 is true, apply the corresponding promotion
5. If condition 2 is false, evaluate condition 3
6. If condition 3 is true, apply the corresponding promotion
7. If all conditions are false, apply the default promotion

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
