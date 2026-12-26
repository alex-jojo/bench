---
name: od-od11-h11
description: |
  Applies "Double points" promotion when a customer has a first order and is a member, using the condition-order-prioritization-schema for evaluation.
---

# OD-od11-h11 Promotion Rule

## Purpose
Applies the "Double points" promotion when a customer has a first order and is a member, using a prioritized condition evaluation schema.

## When to Use
- First-time members (a AND b)
- Conditions must be evaluated in priority order
- Default fallback is required for unqualified cases

## Inputs / Expected Context
- Observations: a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (weekend)
- Condition order: a AND b > c > d > e > f (with default)
- Promotion mapping: a AND b → "Double points"

## Workflow
1. [reuse skill: condition-order-prioritization-schema | when: a AND b > other conditions | provides: promotion selection]
2. Validate against feedback to confirm "Double points" as correct label
3. Ensure default applies if all conditions are false

## Verification
- Confirm "Double points" applies when a AND b are true
- Ensure other conditions (c, d, e, f) are irrelevant if a AND b are true
- Check condition order consistency with schema

## Constraints / Guardrails
- Conditions must use all six facts exactly once
- Promotion mapping must be explicitly defined
- Default must be distinct from all condition mappings
- Condition order determines outcome, not individual fact truth

## Output
Promotion label: "Double points" (confirmed by feedback)
