---
name: evaluate-promotion-conditions
description: |
  Determines the applicable promotion by sequentially evaluating conditions involving subtotal (d), store-brand (e), and weekend (f) facts.
---

# Evaluate Promotion Conditions

## Purpose
Checks three ordered conditions using facts d (subtotal ≥200), e (store-brand), and f (weekend) to determine the first applicable promotion. Applies the default if all conditions are false.

## When to Use
When determining promotions based on order facts d, e, and f in a specific evaluation order.

## Inputs / Expected Context
- Fact d: Merchandise subtotal before discounts and shipping ≥ CNY 200
- Fact e: Order includes store-brand item
- Fact f: Order placed on Saturday or Sunday
- Condition order: d → e → f (or other specified sequence)

## Workflow
1. Check if fact d (subtotal ≥200) is true. If yes, apply "CNY 20 off".
2. If d is false, check if fact e (store-brand) is true. If yes, apply "Double points".
3. If e is false, check if fact f (weekend) is true. If yes, apply "Free shipping".
4. If all facts are false, apply default "No promotion".

## Verification
Confirm the first true condition in the evaluation sequence triggers the corresponding promotion. Validate default applies when all conditions are false.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order
- Each condition uses exactly one of the facts d, e, or f
- Default is only used when all three conditions are false
- Cannot be used independently of promotion mapping rules

## Output
The promotion label determined by the first true condition in the evaluation sequence, or the default if none apply.

[reuse skill: evaluate-promotion-conditions | when: conditions d/e/f evaluation | provides: sequential promotion logic]
