---
name: OD-od01-h15
description: |
  Applies promotion logic by delegating to a shared condition-evaluation skill for weekend orders.
---

# Evaluate Promotion for Weekend Orders

## Purpose
Applies the correct promotion by delegating to a shared condition-evaluation skill, ensuring the first true condition is prioritized.

## When to Use
- When the order is placed on a weekend (fact f) and requires promotion logic based on condition priority.
- When the promotion depends on evaluating conditions in a specific sequence (a → b/c → d/e → f).

## Inputs / Expected Context
- Order facts: a (first order), b (membership), c (app usage), d (subtotal ≥ 200), e (store-brand item), f (weekend).
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion".

## Workflow
[reuse skill: evaluate-promotion-conditions | when: order facts a, b, c, d, e, f | provides: promotion determination]

## Verification
- Confirm the first true condition in the sequence matches the applied promotion.
- Validate that subsequent conditions are not evaluated once a promotion is applied.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order (a → b/c → d/e → f).
- "No promotion" is only applied if all conditions are false.
- Prioritizes the first true condition regardless of other potential matches.

## Output
- The promotion applied based on the first true condition in the sequence.
