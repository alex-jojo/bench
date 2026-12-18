---
name: od-od05-h15
description: |
  Determines promotion using condition-priority-evaluator to select the first true condition among a (first order), d (subtotal ≥200), and f (weekend).
---

# Promotion Decision for First Order Member

## Purpose
Select the correct promotion by evaluating conditions in priority order using the condition-priority-evaluator.

## When to Use
When determining promotions for customers with first order (a), subtotal ≥200 (d), or weekend purchase (f) status.

## Inputs / Expected Context
- `a` (boolean): Customer's first order
- `b` (boolean): Membership status
- `c` (boolean): App placement
- `d` (boolean): Subtotal ≥ CNY 200
- `e` (boolean): Store-brand item
- `f` (boolean): Order placed on Saturday/Sunday

## Workflow
1. [reuse skill: condition-priority-evaluator | when: a,d,f | provides: promotion priority]
2. Use the evaluator's output to select the promotion label
3. If all conditions fail, default to "No promotion"

## Verification
Confirm the promotion matches the first true condition in the evaluator's sequence.

## Constraints / Guardrails
- Relies on condition-priority-evaluator for strict a→d→f order
- Does not handle membership-specific conditions (b) or app placement (c)
- Default applies only when all conditions are false

## Output
The promotion label based on the first true condition: "Double points", "CNY 20 off", "Free shipping", or "No promotion"
