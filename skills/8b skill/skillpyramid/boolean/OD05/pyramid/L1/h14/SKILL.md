---
name: od-od05-h14
description: |
  Determines promotion based on condition priority using a reusable evaluator for a, d, f order
---

# Promotion Decision Maker

## Purpose
Determine the applicable promotion by evaluating conditions in priority order using a shared condition evaluator.

## When to Use
When assessing promotions based on first-time order, subtotal threshold, or weekend purchase conditions.

## Inputs / Expected Context
- `a` (boolean): Customer's first order
- `d` (boolean): Subtotal ≥ CNY 200
- `f` (boolean): Order placed on Saturday/Sunday
- `e` (boolean): Store-brand item presence (handled by downstream logic)

## Workflow
[reuse skill: condition-priority-evaluator | when: a,d,f | provides: promotion priority]
1. Use evaluator output to determine promotion label
2. If evaluator returns "Free shipping" (from d), apply it regardless of e
3. For other promotions, check if e (store-brand item) modifies outcome

## Verification
Confirm promotion matches evaluator's first true condition result and handles e overrides where applicable.

## Constraints / Guardrails
- Relies on condition-priority-evaluator for core priority logic
- e (store-brand item) may modify outcomes beyond basic priority
- Does not handle complex condition combinations

## Output
The promotion label based on priority evaluation: "Double points", "CNY 20 off", "Free shipping", or "No promotion"
