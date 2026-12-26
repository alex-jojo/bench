---
name: OD-od01-h18
description: |
  Applies "Free shipping" promotion when order meets specific criteria, using a generalized promotion evaluation skill.
---

# Evaluate Free Shipping Conditions

## Purpose
Applies "Free shipping" promotion when order meets specific criteria, using a generalized promotion evaluation skill.

## When to Use
- When assessing free shipping eligibility based on order characteristics (subtotal, store-brand item, weekend placement).
- When the promotion logic depends on evaluating conditions in a specific priority order.

## Inputs / Expected Context
- Order facts: d (subtotal ≥ 200), e (store-brand item), f (weekend).
- Promotion options: "Free shipping", "CNY 20 off", "Double points", "No promotion".

## Workflow
[reuse skill: evaluate-promotion-conditions | when: d + e + f | provides: Free shipping]

## Verification
- Confirm the first true condition in the sequence matches the applied promotion.
- Validate that subsequent conditions are not evaluated once a promotion is applied.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order (a → b/c → d/e → f).
- "No promotion" is only applied if all conditions are false.
- Prioritizes the first true condition regardless of other potential matches.

## Output
- The promotion applied based on the first true condition in the sequence.
