---
name: OD-od01-h03
description: |
  **Skill:**
---

**Skill:**  
Determines the promotion based on order conditions using a reusable evaluation process.

# Evaluate Promotion Conditions

## Purpose
Applies the correct promotion by delegating to a reusable evaluation of order conditions in priority order.

## When to Use
- When assessing promotions based on order characteristics (first order, membership, app usage, subtotal, store-brand item, weekend placement).
- When the promotion logic depends on evaluating conditions in a specific priority order.

## Inputs / Expected Context
- Order facts: a (first order), b (membership), c (app usage), d (subtotal ≥ 200), e (store-brand item), f (weekend).
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion".

## Workflow
[reuse skill: evaluate-promotion-conditions | when: a (first order), b AND c (membership and app), d AND e (subtotal and store-brand), f (weekend) | provides: promotion result]

## Verification
- Confirm the first true condition in the sequence matches the applied promotion.
- Validate that subsequent conditions are not evaluated once a promotion is applied.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order (a → b/c → d/e → f).
- "No promotion" is only applied if all conditions are false.
- Prioritizes the first true condition regardless of other potential matches.

## Output
- The promotion applied based on the first true condition in the sequence.
