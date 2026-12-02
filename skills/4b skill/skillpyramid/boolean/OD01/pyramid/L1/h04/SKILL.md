---
name: OD-od01-h04
description: |
  Applies "Double points" promotion based on first true condition in evaluation sequence.
---

# Evaluate Double Points Promotion

## Purpose
Applies the "Double points" promotion when the first true condition in the evaluation sequence is met.

## When to Use
- When assessing promotions for orders based on first order status, membership, app usage, subtotal, store-brand item, or weekend placement.
- When the promotion logic depends on evaluating conditions in a specific priority order.

## Inputs / Expected Context
- Order facts: a (first order), b (membership), c (app usage), d (subtotal ≥ 200), e (store-brand item), f (weekend).
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion".

## Workflow
[reuse skill: evaluate-promotion-conditions | when: a, b AND c, d AND e, f | provides: promotion result]

## Verification
- Confirm the first true condition in the sequence matches the applied promotion.
- Validate that subsequent conditions are not evaluated once a promotion is applied.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order (a → b/c → d/e → f).
- "No promotion" is only applied if all conditions are false.
- Prioritizes the first true condition regardless of other potential matches.

## Output
- The promotion applied based on the first true condition in the sequence.
