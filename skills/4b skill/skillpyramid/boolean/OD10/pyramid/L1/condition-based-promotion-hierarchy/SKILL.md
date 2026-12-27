---
name: condition-based-promotion-hierarchy
description: |
  A high-level framework for evaluating three sequential conditions with AND logic to determine promotions, delegating evaluation to a reusable sequential condition evaluator.
---

# Condition-based Promotion Hierarchy with Sequential Evaluation

## Purpose
A framework for evaluating three distinct conditions in sequence to determine applicable promotions, delegating the sequential evaluation process to a reusable component.

## When to Use
- When promotions are determined by evaluating three sequential conditions with AND logic
- When each condition uses two distinct facts
- When all six facts (a, b, c, d, e, f) must be used exactly once across conditions

## Inputs / Expected Context
- Three conditions, each combining two unique facts with AND logic
- A default promotion value
- The six facts (a, b, c, d, e, f) used exactly once across conditions

## Workflow
[reuse skill: sequential-condition-evaluator | when: evaluating three sequential conditions with AND logic | provides: sequential evaluation of conditions using all six facts exactly once]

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
