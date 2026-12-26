---
name: OD-od01-h09
description: |
  Determines the applicable promotion based on order characteristics using a shared evaluation logic.
---

# Evaluate Promotion for Store-Brand and Weekend Orders

## Purpose
Applies the correct promotion by evaluating order conditions through a shared evaluation skill.

## When to Use
- When assessing promotions for orders with store-brand items (e) and weekend placements (f).
- When the promotion logic depends on a shared evaluation of order conditions.

## Inputs / Expected Context
- Order facts: a (first order), b (membership), c (app usage), d (subtotal ≥ 200), e (store-brand item), f (weekend).
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion".

## Workflow
[reuse skill: evaluate-promotion-conditions | when: a, b, c, d, e, f | provides: promotion decision]

## Verification
- Confirm the shared evaluation skill correctly identifies the first true condition in the sequence.
- Validate that "Free shipping" is applied when e or f are true, as per the example scenario.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order (a → b/c → d/e → f).
- "No promotion" is only applied if all conditions are false.
- Prioritizes the first true condition regardless of other potential matches.

## Output
- The promotion applied based on the first true condition in the sequence.
