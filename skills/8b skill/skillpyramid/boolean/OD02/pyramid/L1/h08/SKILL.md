---
name: OD-od02-h08
description: |
  Determines promotion based on order facts using shared condition evaluation logic.
---

# Promotion Decision for Store-Brand Orders

## Purpose
Applies the "No promotion" default when specific order conditions (e.g., store-brand items, weekend placement) are met but the promotion logic fails to trigger any eligible offer.

## When to Use
When evaluating orders with store-brand items (e) and weekend placement (f) that do not meet promotion criteria.

## Inputs / Expected Context
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (weekend).
- Promotion selection logic from Condition-Evaluation-Logic.

## Workflow
1. [reuse skill: Condition-Evaluation-Logic | when: promotion conditions are checked | provides: ordered condition evaluation]
2. If all conditions fail, apply "No promotion" default as specified in the shared logic.

## Verification
Confirm "No promotion" is selected when conditions involving e, f, and b are met but no promotion criteria are satisfied.

## Constraints / Guardrails
- Relies on Condition-Evaluation-Logic for condition ordering and fact usage.
- Must ensure facts e, f, and b are included in the three conditions as per the shared pattern.

## Output
Promotion label: "No promotion" when conditions fail to trigger any eligible offer.
