---
name: od-od01-h03
description: |
  Determines promotion based on first-order status (a) and delegates d/e/f evaluation to shared logic.
---

# OD-od01-h03 Promotion Decision

## Purpose
Applies "Double points" for first-time orders (a) or delegates to shared promotion evaluation for other conditions.

## When to Use
When determining promotions for orders where the customer has a first order (a) or requires evaluation of subtotal (d), store-brand (e), and weekend (f) facts.

## Inputs / Expected Context
- Fact a: Customer's first order
- Fact d: Merchandise subtotal before discounts and shipping ≥ CNY 200
- Fact e: Order includes store-brand item
- Fact f: Order placed on Saturday or Sunday
- Promotion mapping rules for d/e/f

## Workflow
1. Check if fact a (first order) is true. If yes, apply "Double points".
2. If a is false, [reuse skill: evaluate-promotion-conditions | when: non-first order | provides: d/e/f promotion logic] to determine promotion based on the first true condition among d, e, f.

## Verification
Confirm "Double points" is applied when a is true. Validate shared logic handles d/e/f conditions when a is false.

## Constraints / Guardrails
- Fact a must be evaluated first
- Shared logic assumes d/e/f are evaluated in sequence
- Cannot be used independently of promotion mapping rules

## Output
The promotion label determined by fact a or the shared evaluation of d/e/f conditions.
