---
name: OD-od01-h07
description: |
  Applies "Double points" promotion based on order conditions, delegating to a shared evaluation skill.
---

# OD-od01-h07: Double Points Promotion

## Purpose
Applies "Double points" promotion when the first valid condition (a or b AND c) is met, using a shared promotion evaluation skill.

## When to Use
- When verifying "Double points" promotion for first orders or member-app orders.
- When the promotion logic depends on sequential condition evaluation.

## Inputs / Expected Context
- Order facts: a (first order), b (membership), c (app usage), d (subtotal ≥ 200), e (store-brand item), f (weekend).
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion".

## Workflow
[reuse skill: evaluate-promotion-conditions | when: a or (b AND c) | provides: promotion decision]
The skill delegates to the shared promotion evaluation logic, which checks conditions in order (a → b/c → d/e → f) and applies the first true condition. "Double points" is selected when a is true or (b AND c) is true.

## Verification
- Confirm the first true condition in the sequence matches the applied promotion.
- Validate that the "Double points" label is only applied when a or (b AND c) is true.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order (a → b/c → d/e → f).
- "No promotion" is only applied if all conditions are false.
- Prioritizes the first true condition regardless of other potential matches.

## Output
The promotion applied based on the first true condition in the sequence, with "Double points" selected for a or (b AND c).
