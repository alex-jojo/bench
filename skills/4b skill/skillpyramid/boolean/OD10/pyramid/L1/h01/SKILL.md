---
name: OD-od10-h01
description: |
  Evaluates three sequential conditions with AND logic to determine promotions, using all six facts exactly once. Delegates to sequential-condition-evaluator for condition evaluation.
---

# OD-od10-h01: Order Promotion Evaluation

## Purpose
Evaluates three sequential conditions with AND logic to determine promotions, using all six facts exactly once. Delegates condition evaluation to a reusable framework.

## When to Use
- When promotions depend on evaluating three sequential conditions with AND logic
- When all six facts (a, b, c, d, e, f) must be used exactly once across conditions
- When the outcome is "No promotion" after all conditions fail

## Inputs / Expected Context
- Three conditions, each combining two unique facts with AND logic
- A default promotion value ("No promotion")
- The six facts (a, b, c, d, e, f) used exactly once across conditions

## Workflow
[reuse skill: sequential-condition-evaluator | when: evaluating three conditions in sequence | provides: promotion result]
1. Pass the three conditions and default promotion to the sequential-condition-evaluator
2. The evaluator sequentially checks each condition:
   - Condition 1: (a and d) → true (a and d are true) would trigger "Double points"
   - Condition 2: (c and e) → true (c and e are true) would trigger "CNY 20 off"
   - Condition 3: (b or f) → false (b and f are false)
3. Since all conditions fail, the default "No promotion" is applied

## Verification
- Confirm the first true condition in the sequence
- Validate that all six facts are used exactly once
- Ensure conditions are evaluated in the specified order
- Verify the default promotion is applied when all conditions are false

## Constraints / Guardrails
- Conditions must use two distinct facts each with AND logic
- All six facts must be used exactly once across conditions
- Conditions must be evaluated in the specified order
- Default promotion applies only when all conditions are false

## Output
The promotion applied based on the first true condition in the sequence, or the default promotion if none are true.
