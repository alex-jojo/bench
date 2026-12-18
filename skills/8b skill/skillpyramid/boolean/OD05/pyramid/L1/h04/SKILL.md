---
name: od-od05-h04
description: |
  Determines promotion using condition-priority-evaluator for ordered condition checks
---

# Order Promotion Evaluator

## Purpose
Determine promotion by evaluating conditions in priority order using a delegated condition evaluator.

## When to Use
When assessing promotions based on first-order eligibility, subtotal thresholds, or weekend purchases.

## Inputs / Expected Context
- `a` (boolean): Customer's first order
- `d` (boolean): Subtotal ≥ CNY 200
- `f` (boolean): Order placed on Saturday/Sunday

## Workflow
1. [reuse skill: condition-priority-evaluator | when: a,d,f | provides: promotion priority evaluation]
2. Return evaluator's output as final promotion label

## Verification
Confirm promotion matches evaluator's determination of first true condition.

## Constraints / Guardrails
- Relies on condition-priority-evaluator's strict a→d→f evaluation order
- Does not handle condition combinations (e.g., `a AND b`)
- Assumes evaluator handles all condition logic

## Output
The promotion label based on first true condition: "Double points", "CNY 20 off", "Free shipping", or "No promotion"
