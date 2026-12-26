---
name: od-od11-h20
description: |
  Applies the condition-order-prioritization-schema to evaluate promotions for instance H20 with specific condition mappings and prioritization.
---

# OD-od11-h20 Promotion Evaluation

## Purpose
Selects a promotion for instance H20 by evaluating three paired conditions against the condition-order-prioritization-schema.

## When to Use
- Evaluating promotions for orders meeting H20's condition structure
- When conditions require paired facts (a+b, c+d, e+f)
- Default "No promotion" applies if no conditions are met

## Inputs / Expected Context
- Observations: a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (weekend)
- Conditions: (a and b), (c and d), (e and f)
- Promotion mapping: (a+b → "Double points"), (c+d → "CNY 20 off"), (e+f → "Free shipping")
- Default: "No promotion"

## Workflow
1. [reuse skill: condition-order-prioritization-schema | when: (a and b) > (c and d) > (e and f) | provides: promotion selection]
2. Validate that conditions use all six facts exactly once
3. Confirm default applies when no conditions are satisfied
4. Check that standalone facts (a, d, f) alone do not trigger promotions

## Verification
- Confirm "No promotion" when none of (a+b), (c+d), (e+f) are true
- Ensure conditions are evaluated in specified order
- Verify feedback rules out standalone fact triggers

## Constraints / Guardrails
- Conditions must use all six facts exactly once
- Promotion mappings must match schema's format
- Default must be distinct from condition mappings
- Condition order is fixed as (a+b) > (c+d) > (e+f)

## Output
Selected promotion label from: ["Double points", "CNY 20 off", "Free shipping", "No promotion"]
