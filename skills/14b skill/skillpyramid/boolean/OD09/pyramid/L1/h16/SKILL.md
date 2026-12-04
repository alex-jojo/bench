---
name: od-od09-h16
description: |
  Evaluate weekend subtotal promotion using shared promotion evaluation logic.
---

# Evaluate Weekend Subtotal Promotion

## Purpose
Determine if "CNY 20 off" applies to weekend orders with subtotal ≥ CNY 200 by delegating to standardized promotion evaluation rules.

## When to Use
When assessing promotions for orders with fact **d** (subtotal ≥ 200) and **f** (weekend placement), requiring standardized evaluation hierarchy.

## Inputs / Expected Context
- Boolean values for facts a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand), f (weekend)

## Workflow
[reuse skill: evaluate-promotion-conditions | when: promotion evaluation needed | provides: promotion selection logic]

## Verification
Confirm the shared promotion evaluation sequence is followed: a AND b → d AND e → f AND c → default. Verify that "CNY 20 off" only triggers when f AND c are true *after* higher-priority conditions fail.

## Constraints / Guardrails
- Must use shared promotion evaluation logic
- Cannot override the standardized condition hierarchy
- Must respect that "CNY 20 off" requires both weekend placement (f) and app usage (c)
- Must ensure higher-priority promotions (e.g., "Double points") take precedence

## Output
The correct promotion label ("CNY 20 off" if applicable, or another promotion based on shared logic)
