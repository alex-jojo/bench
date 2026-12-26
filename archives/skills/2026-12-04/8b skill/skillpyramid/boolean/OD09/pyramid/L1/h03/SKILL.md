---
name: od-od09-h03
description: |
  Applies "Double points" promotion for first-time orders via condition evaluation sequence
---

# Promotion for First-Time Orders

## Purpose
Applies "Double points" promotion to first-time orders by leveraging the condition evaluation sequence.

## When to Use
When handling orders where the customer's first order (a = true) triggers a promotion override.

## Inputs / Expected Context
- Conditions a-f (first order, membership, app, subtotal ≥200, store-brand item, Saturday/Sunday)
- Promotion mappings (a → "Double points")

## Workflow
[reuse skill: condition-evaluation-sequence | when: a = true | provides: sequential condition check]
1. The shared sequence ensures "Double points" is applied when a = true, overriding other conditions

## Verification
Confirm "Double points" is applied when a = true. Validate that the sequence correctly prioritizes condition a.

## Constraints / Guardrails
- Only applies when a = true
- Relies on condition-evaluation-sequence to handle condition ordering
- Does not support other promotion mappings

## Output
"Double points" promotion for first-time orders
