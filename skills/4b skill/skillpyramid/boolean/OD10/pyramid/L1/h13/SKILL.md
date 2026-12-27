---
name: od-od10-h13-revised
description: |
  A revised version of the first-order promotion logic using the sequential condition evaluator to ensure all six facts are used exactly once.
---

# Revised First-Order Promotion Logic

## Purpose
A skill that delegates promotion determination to a sequential condition evaluator, ensuring all six facts (a, b, c, d, e, f) are used exactly once in evaluating three conditions with AND logic.

## When to Use
- When promotions depend on evaluating three sequential conditions with AND logic
- When each condition uses two distinct facts
- When all six facts must be used exactly once across conditions

## Inputs / Expected Context
- Three conditions, each combining two unique facts with AND logic
- A default promotion value
- The six facts (a, b, c, d, e, f) used exactly once across conditions

## Workflow
[reuse skill: sequential-condition-evaluator | when: a AND c | provides: first-order promotion check]
[reuse skill: sequential-condition-evaluator | when: c AND d | provides: app-subtotal promotion check]
[reuse skill: sequential-condition-evaluator | when: e AND f | provides: store-brand-weekend promotion check]
[reuse skill: sequential-condition-evaluator | when: (a AND c) OR (c AND d) OR (e AND f) | provides: default promotion fallback]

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
