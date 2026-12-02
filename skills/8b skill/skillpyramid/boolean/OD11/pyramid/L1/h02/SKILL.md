---
name: od-od11-h02
description: |
  Determines promotion for orders with zero prior orders and member status, delegating condition evaluation to the shared schema.
---

# Order Evaluation for Zero Prior Orders

## Purpose
Applies the condition-order-prioritization-schema to orders with zero prior orders (a) and member status (b), using specific condition combinations and default fallback.

## When to Use
- Orders with **a = zero prior orders** and **b = member**
- Conditions (c, d, e, f) are false
- Promotion mapping requires schema delegation

## Inputs / Expected Context
- Observations: a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (weekend)
- Condition order: a > b > c > d > e > f
- Promotion mapping: a → "Double points", d → "CNY 20 off", f → "Free shipping"
- Default promotion: "No promotion"

## Workflow
1. [reuse skill: condition-order-prioritization-schema | when: a and b are true | provides: promotion selection]
2. Validate feedback to confirm "Free shipping" is invalid
3. Confirm default "No promotion" applies when all conditions (d, e, f) are false

## Verification
- Confirm schema selects "No promotion" when a is true and other conditions are false
- Ensure default applies when no condition mappings match
- Check condition order consistency with schema

## Constraints / Guardrails
- Conditions must use all six facts exactly once
- Promotion mapping must align with schema definitions
- Default must remain distinct from condition mappings
- Feedback validation is required for label confirmation

## Output
Promotion label from: ["Double points", "CNY 20 off", "Free shipping", "No promotion"]
