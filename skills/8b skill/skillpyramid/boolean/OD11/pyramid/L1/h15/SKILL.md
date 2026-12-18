---
name: od-od11-h15
description: |
  Applies "No promotion" when conditions for other promotions are not met, using shared condition evaluation logic
---

# Promotion Decision for Order Conditions

## Purpose
Applies "No promotion" when conditions for other promotions are not met, using shared condition evaluation logic.

## When to Use
When an order meets multiple qualifying facts (first order, member, app usage, subtotal ≥200, weekend) but lacks store-brand items, resulting in no applicable promotion.

## Inputs / Expected Context
- Order facts: a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (Saturday)
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
1. [reuse skill: condition-evaluation-logic | when: conditions a-f are checked in sequence | provides: promotion selection]

## Verification
Confirm "No promotion" is selected when conditions a-f are not satisfied in any order.

## Constraints / Guardrails
- Must use shared condition evaluation logic from condition-evaluation-logic
- Conditions a-f must be checked in sequential order
- Default "No promotion" only applies when all conditions are false
- Cannot implement promotion-specific logic directly

## Output
"No promotion" when conditions a-f are not satisfied
