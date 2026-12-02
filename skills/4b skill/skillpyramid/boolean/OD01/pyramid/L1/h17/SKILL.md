---
name: OD-od01-h17
description: |
  Evaluates promotion based on membership and app usage, delegating to a shared condition evaluator.
---

# Evaluate Promotion Conditions for Member + App Order

## Purpose
Determines the correct promotion by delegating to a shared condition evaluator that checks order characteristics in priority order.

## When to Use
- When assessing promotions for orders involving membership (b) and app usage (c).
- When the promotion logic depends on evaluating conditions in a specific priority order.

## Inputs / Expected Context
- Order facts: a (first order), b (membership), c (app usage), d (subtotal ≥ 200), e (store-brand item), f (weekend).
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion".

## Workflow
[reuse skill: evaluate-promotion-conditions | when: order characteristics | provides: promotion determination]

## Verification
- Confirm the first true condition in the sequence matches the applied promotion.
- Validate that subsequent conditions are not evaluated once a promotion is applied.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order (a → b/c → d/e → f).
- "No promotion" is only applied if all conditions are false.
- Prioritizes the first true condition regardless of other potential matches.

## Output
- The promotion applied based on the first true condition in the sequence.
