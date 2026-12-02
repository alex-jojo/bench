---
name: OD-od01-h02
description: |
  Applies "CNY 20 off" promotion when an order includes a store-brand item (e) and was placed on a weekend (f), leveraging the promotion evaluation logic.
---

# Evaluate Store-Brand Weekend Promotion

## Purpose
Applies "CNY 20 off" promotion when an order includes a store-brand item and was placed on a weekend, using the standardized promotion evaluation process.

## When to Use
- When an order meets the criteria of having a store-brand item (e) and being placed on a weekend (f).
- When the promotion logic should follow the priority order defined in the promotion evaluation system.

## Inputs / Expected Context
- Order facts: e (store-brand item), f (weekend).
- Promotion options: "CNY 20 off", "Double points", "Free shipping", "No promotion".

## Workflow
[reuse skill: evaluate-promotion-conditions | when: e and f | provides: promotion evaluation logic]

## Verification
- Confirm the first true condition in the sequence matches the applied promotion.
- Validate that subsequent conditions are not evaluated once a promotion is applied.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order (a → b/c → d/e → f).
- "No promotion" is only applied if all conditions are false.
- Prioritizes the first true condition regardless of other potential matches.

## Output
- The promotion applied based on the first true condition in the sequence.
