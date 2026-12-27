---
name: sequential-condition-evaluator
description: |
  A framework for evaluating three sequential conditions with AND logic to determine promotions, ensuring all six facts are used exactly once.
---

# Sequential Condition Evaluator

## Purpose
A reusable framework for sequentially evaluating three conditions with AND logic to determine promotions, using all six facts (a, b, c, d, e, f) exactly once.

## When to Use
- When promotions depend on evaluating three sequential conditions with AND logic
- When each condition uses two distinct facts
- When all six facts must be used exactly once across conditions

## Inputs / Expected Context
- Three conditions, each combining two unique facts with AND logic
- A default promotion value
- The six facts (a, b, c, d, e, f) used exactly once across conditions

## Workflow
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
The promotion applied based on the first true condition in the sequence, or the default promotion if none are true.
