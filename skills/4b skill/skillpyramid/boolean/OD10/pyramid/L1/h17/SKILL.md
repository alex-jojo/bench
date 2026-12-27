---
name: OD-od10-h17
description: |
  Evaluates sequential conditions to determine promotions, delegating to the sequential-condition-evaluator framework.
---

# OD-od10-h17

## Purpose
Evaluates three sequential conditions with AND logic to determine promotions, using all six facts exactly once and delegating to the sequential-condition-evaluator.

## When to Use
- When promotions depend on evaluating three sequential conditions with AND logic
- When each condition uses two distinct facts
- When all six facts (a, b, c, d, e, f) must be used exactly once across conditions

## Inputs / Expected Context
- Three conditions: (b and c), (d and e), (f or a)
- Default promotion: "No promotion"
- The six facts (a, b, c, d, e, f) used exactly once across conditions

## Workflow
[reuse skill: sequential-condition-evaluator | when: (b and c), (d and e), (f or a) | provides: promotion decision]
Evaluate the three conditions in sequence. If the first condition (b and c) is true, apply the corresponding promotion. If false, evaluate the second condition (d and e). If false, evaluate the third condition (f or a). If all conditions are false, apply the default promotion "No promotion".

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
