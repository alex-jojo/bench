---
name: od-od05-h13
description: |
  Applies "CNY 20 off" promotion when the condition-priority-evaluator identifies subtotal threshold (d) as the first true condition.
---

# Promotion Rule for CNY 20 off

## Purpose
Apply "CNY 20 off" promotion when the condition-priority-evaluator determines subtotal ≥ CNY 200 (fact d) is the first valid condition in the evaluation sequence.

## When to Use
When assessing promotions where subtotal ≥ CNY 200 (fact d) is the first true condition among a, d, and f.

## Inputs / Expected Context
- `a` (boolean): Customer's first order
- `d` (boolean): Subtotal ≥ CNY 200
- `f` (boolean): Order placed on Saturday/Sunday

## Workflow
1. [reuse skill: condition-priority-evaluator | when: evaluate condition priority | provides: promotion decision]
2. Return the promotion label provided by the condition-priority-evaluator

## Verification
Confirm the promotion is applied only when the evaluator identifies d as the first true condition in the evaluation sequence.

## Constraints / Guardrails
- Relies on condition-priority-evaluator to handle condition ordering
- Does not handle condition combinations (e.g., `a AND b`)
- Assumes evaluator's strict a → d → f order

## Output
The promotion label "CNY 20 off" when d is the first true condition, or the evaluator's default result
