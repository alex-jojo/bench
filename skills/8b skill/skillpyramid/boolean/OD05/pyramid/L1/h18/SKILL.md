---
name: od-od05-h18
description: |
  Applies "CNY 20 off" promotion when conditions meet the priority criteria defined by the condition-priority-evaluator.
---

# Promotion Application for CNY 20 off

## Purpose
Determine if "CNY 20 off" promotion applies based on condition priority evaluation.

## When to Use
When assessing promotions where a subtotal ≥ CNY 200 (fact **d**) is the primary trigger, with secondary consideration for store-brand items (fact **e**) and weekend purchases (fact **f**).

## Inputs / Expected Context
- `a` (boolean): Customer's first order
- `d` (boolean): Subtotal ≥ CNY 200
- `f` (boolean): Order placed on Saturday/Sunday
- `e` (boolean): Order includes store-brand item (context-specific logic)

## Workflow
1. [reuse skill: condition-priority-evaluator | when: evaluating promotion conditions | provides: prioritized promotion decision]
2. If the evaluator returns "CNY 20 off", apply the promotion to the order.
3. If conditions fail to meet any priority criteria, default to "No promotion".

## Verification
Confirm the promotion matches the first true condition in the evaluation sequence, with priority given to **d** over **e** or **f**.

## Constraints / Guardrails
- Relies on condition-priority-evaluator for strict a → d → f ordering
- Does not handle condition combinations (e.g., `a AND b`)
- Context-specific logic for store-brand items (fact **e**) remains in separate skills

## Output
The promotion label based on the first true condition: "CNY 20 off" or "No promotion"
