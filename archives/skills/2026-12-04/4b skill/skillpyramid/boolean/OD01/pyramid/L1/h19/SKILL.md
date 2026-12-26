---
name: OD-od01-h19
description: |
  Determines the "Double points" promotion when the customer is a member (b) and the order includes a store-brand item (e), delegating to the general promotion evaluation logic.
---

# Evaluate Member + Store-Brand Promotion

## Purpose
Applies "Double points" promotion when the customer is a member (b) and the order includes a store-brand item (e), using the general promotion evaluation logic.

## When to Use
- When assessing promotions for members with store-brand items.
- When the promotion logic depends on the general condition evaluation sequence.

## Inputs / Expected Context
- Order facts: a (first order), b (membership), c (app usage), d (subtotal ≥ 200), e (store-brand item), f (weekend).
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion".

## Workflow
[reuse skill: evaluate-promotion-conditions | when: b AND e | provides: promotion evaluation logic]
1. Delegates to the general promotion evaluation logic to determine the applicable promotion.
2. The general logic evaluates conditions in order: a → b AND c → d AND e → f → no promotion.
3. If the general logic identifies "Double points" as the first true condition, applies it.

## Verification
- Confirm the general evaluation logic correctly identifies "Double points" for member + store-brand item scenarios.
- Validate that the promotion is applied based on the first true condition in the sequence.

## Constraints / Guardrails
- Delegates to the general evaluation logic without reimplementing condition checks.
- Prioritizes the first true condition in the sequence as per the general logic.
- Ensures the promotion is only applied when the general logic determines it.

## Output
- The promotion applied based on the general evaluation logic, which is "Double points" for member + store-brand item scenarios.
