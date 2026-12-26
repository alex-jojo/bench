---
name: OD-od01-h20
description: |
  Determines the correct promotion by evaluating order conditions in sequence using the promotion evaluation logic.
---

# OD-od01-h20

## Purpose
Applies the correct promotion based on order characteristics by delegating to a standardized evaluation process.

## When to Use
- When assessing promotions for orders with specific attributes (first order, membership, app usage, subtotal, store-brand item, weekend placement).
- When the promotion logic depends on evaluating conditions in a specific priority order.

## Inputs / Expected Context
- Order facts: a (first order), b (membership), c (app usage), d (subtotal ≥ 200), e (store-brand item), f (weekend).
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion".

## Workflow
[reuse skill: evaluate-promotion-conditions | when: a, b, c, d, e, f | provides: promotion evaluation logic]
