---
name: OD-od10-h10
description: |
  Determines promotion based on sequential condition evaluation using all six facts exactly once
---

# OD-od10-h10 PromotionEvaluator

## Purpose
Delegates promotion determination to a sequential condition evaluator that uses all six facts (a, b, c, d, e, f) exactly once across three conditions

## When to Use
- When promotions depend on evaluating three sequential conditions with AND logic
- When all six facts must be used exactly once across conditions
- When conditions involve combinations of membership status, order type, subtotal, store-brand items, and day of week

## Inputs / Expected Context
- Three conditions, each combining two unique facts with AND logic
- A default promotion value
- The six facts (a, b, c, d, e, f) used exactly once across conditions

## Workflow
[reuse skill: sequential-condition-evaluator | when: three conditions with AND logic | provides: promotion determination]
The skill delegates to the sequential-condition-evaluator framework, which:
1. Evaluates condition 1 (e.g., a AND c AND d)
2. If false, evaluates condition 2 (e.g., b AND e AND f)
3. If false, evaluates condition 3 (e.g., c AND e AND a)
4. If all conditions false, applies "No promotion" default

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
