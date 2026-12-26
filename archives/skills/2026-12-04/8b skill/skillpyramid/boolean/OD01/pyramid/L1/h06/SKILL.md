---
name: od-od01-h06
description: |
  Applies the "No promotion" default when all conditions (a–f) are false, reusing the CNY 20 off promotion condition check for structured evaluation.
---

# No Promotion Default Check

## Purpose
Applies the "No promotion" default when none of the specified conditions (a–f) are met. Reuses the CNY 20 off promotion condition check for structured evaluation.

## When to Use
- When evaluating promotions for orders where all conditions (a–f) are false.
- As a fallback when no other promotion rules apply.

## Inputs / Expected Context
- Order facts: `a` (first order), `b` (member), `c` (app), `d` (subtotal ≥200), `e` (store-brand), `f` (weekend).
- Condition evaluation order: `e` → `d` → `f` (from CNY 20 off promotion logic).

## Workflow
1. [reuse skill: cny-20-off-promotion-condition-check | when: conditions e,d,f are evaluated | provides: promotion logic]
2. If the result is "CNY 20 off", apply "CNY 20 off".
3. Else, apply "No promotion".

## Verification
- Confirm "No promotion" is selected when all conditions (a–f) are false.
- Ensure the CNY 20 off condition check is correctly referenced for evaluation.

## Constraints / Guardrails
- Relies on the CNY 20 off promotion condition check for structured evaluation.
- Does not handle promotions other than "No promotion" or "CNY 20 off".

## Output
- "CNY 20 off" if any condition (e, d, f) is true and evaluated first.
- "No promotion" if all conditions are false.
