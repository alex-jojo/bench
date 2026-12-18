---
name: OD-od02-h02
description: |
  Applies promotion based on app placement and weekend ordering when conditions are met.
---

# OD-od02-h02 Promotion Logic

## Purpose
Determines promotions for orders placed via the app on weekends when specific conditions are met.

## When to Use
When evaluating promotions for orders with the following characteristics: placed via the app (c = true), on Saturday/Sunday (f = true), and with a subtotal below CNY 200 (d = false).

## Inputs / Expected Context
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (weekend).
- Promotion conditions: 
  - Condition 1: `c (app) OR a (first order)` → "Free shipping"
  - Condition 2: `b (member) AND d (subtotal ≥200)` → "CNY 20 off"
  - Condition 3: `e (store-brand) OR f (weekend)` → "Double points"
- Default: "No promotion"

## Workflow
1. [reuse skill: Condition-Evaluation-Logic | when: conditions are evaluated | provides: promotion selection]

## Verification
Confirm promotion selection by checking:
- The order was placed via the app (c = true) and on a weekend (f = true).
- The first true condition triggers the correct label ("Free shipping" for app placement).

## Constraints / Guardrails
- Conditions must be evaluated in strict order; earlier conditions override later ones.
- Facts must be used exactly once across conditions.
- Only applies to orders with c = true and f = true.

## Output
Promotion label: "Free shipping" (if c = true), "CNY 20 off" (if b = true and d = true), "Double points" (if f = true), or "No promotion" (if none apply).
