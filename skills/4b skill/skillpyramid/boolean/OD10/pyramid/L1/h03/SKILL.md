---
name: od-od10-h03
description: |
  Evaluates promotions based on sequential conditions using the shared condition-based promotion hierarchy framework.
---

# Condition-Based Promotion Hierarchy

## Purpose
A reusable framework for evaluating promotions through sequential conditions, leveraging the shared promotion determination logic.

## When to Use
- When promotions depend on evaluating three sequential conditions with AND logic
- When each condition uses two distinct facts
- When all six facts (a, b, c, d, e, f) must be used exactly once across conditions

## Inputs / Expected Context
- Three conditions, each combining two unique facts with AND logic
- A default promotion value
- The six facts (a, b, c, d, e, f) used exactly once across conditions

## Workflow
[reuse skill: sequential-condition-evaluator | when: d (subtotal ≥ CNY 200) and e (store-brand item) | provides: first true condition evaluation]
1. Evaluate condition 1: Check if d (subtotal ≥ CNY 200) and e (store-brand item) are true
2. If condition 1 is true, apply "CNY 20 off"
3. If condition 1 is false, evaluate subsequent conditions
4. If all conditions are false, apply default promotion "No promotion"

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
