---
name: od-od11-h13
description: |
  Determines promotion for first-time members with store-brand items and non-app orders
---

# Promotion Decision for First-Time Members

## Purpose
Applies "No promotion" when conditions for other promotions are not met, using shared condition evaluation logic.

## When to Use
For first orders (a) from members (b) placed via non-app (c false), with store-brand items (e) and non-weekend (f false) purchases.

## Inputs / Expected Context
- Conditions a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (Saturday)
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
[reuse skill: condition-evaluation-logic | when: conditions a-f are checked in sequence | provides: promotion selection]

## Verification
Confirm "No promotion" is selected when none of the conditions a-f are met, as per the instance-specific scenario.

## Constraints / Guardrails
- Must use all six facts (a-f) exactly once
- Evaluation order is strictly sequential
- Default "No promotion" only applies when all conditions are false
- Promotion-specific logic must be handled separately

## Output
The promotion label based on the first true condition or "No promotion" as default
