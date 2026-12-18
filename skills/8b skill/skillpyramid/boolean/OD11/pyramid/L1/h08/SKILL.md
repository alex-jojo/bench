---
name: od-od11-h08
description: |
  Applies "CNY 20 off" promotion when the first true condition among a-f is app (c) or subtotal ≥200 (d), using the shared condition evaluation framework
---

# CNY 20 off Promotion Logic

## Purpose
Applies the "CNY 20 off" promotion when the first true condition in the sequential evaluation (a-f) is app usage (c) or subtotal threshold (d), using the shared condition evaluation framework.

## When to Use
When selecting promotions based on app usage (c) or subtotal threshold (d) as the first qualifying condition, prioritizing these over other conditions.

## Inputs / Expected Context
- Conditions a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (Saturday)
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
1. [reuse skill: condition-evaluation-logic | when: conditions a-f are evaluated | provides: promotion label]
2. If the first true condition is c (app) or d (subtotal ≥200), apply "CNY 20 off"
3. If no conditions are met, default to "No promotion"

## Verification
Confirm "CNY 20 off" is applied when app (c) or subtotal ≥200 (d) is the first true condition, overriding other conditions like first-order (a) or membership (b).

## Constraints / Guardrails
- Conditions must use all six facts (a-f) exactly once
- Evaluation order is strictly sequential
- Promotion-specific logic must be handled separately
- Default "No promotion" only applies when all conditions are false

## Output
The promotion label "CNY 20 off" when app (c) or subtotal ≥200 (d) is the first true condition, or "No promotion" as default
