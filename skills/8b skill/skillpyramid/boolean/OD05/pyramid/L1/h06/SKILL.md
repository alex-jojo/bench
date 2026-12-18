---
name: od05-h06
description: |
  Applies "Double points" promotion for first-time orders by reusing the shared condition evaluation logic.
---

# First-Time Order Promotion

## Purpose
Apply "Double points" promotion when the customer places their first order by reusing the shared condition evaluation logic.

## When to Use
When assessing promotions for first-time orders (a = true), delegating condition evaluation to the shared priority resolver.

## Inputs / Expected Context
- `a` (boolean): Customer's first order
- `d` (boolean): Subtotal ≥ CNY 200
- `f` (boolean): Order placed on Saturday/Sunday
[reuse skill: condition-priority-evaluator | when: a = true | provides: promotion decision]

## Workflow
1. Evaluate conditions using the condition-priority-evaluator skill
2. Return the promotion label from the evaluator's decision

## Verification
Confirm "Double points" is applied when `a` is true, and the shared evaluator handles other condition combinations.

## Constraints / Guardrails
- Relies on condition-priority-evaluator to enforce a → d → f evaluation order
- Does not handle condition combinations (e.g., `a AND b`)
- "Double points" takes priority when `a` is true, per original guidance

## Output
Promotion label: "Double points" (when `a` is true) or result from condition-priority-evaluator
