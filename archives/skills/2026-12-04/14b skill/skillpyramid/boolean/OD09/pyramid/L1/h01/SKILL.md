---
name: OD-od09-h01
description: |
  Determine promotion eligibility for member app-orders with store-brand items and weekend placements by delegating to shared promotion evaluation logic.
---

# Evaluate Member App-Order Promotion Eligibility

## Purpose
Identify the correct promotion for members placing app-orders with store-brand items on weekends, using a standardized condition evaluation sequence.

## When to Use
When assessing promotions for members (b) who placed app-orders (c) with store-brand items (e) on weekends (f), and subtotal ≥ CNY 200 (d).

## Inputs / Expected Context
- Boolean values for facts a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand), f (weekend)

## Workflow
[reuse skill: evaluate-promotion-conditions | when: promotion evaluation needed | provides: promotion selection logic]
1. Delegate to `evaluate-promotion-conditions` with all six facts (a-f)

## Verification
Confirm the shared skill's evaluation sequence correctly rules out "CNY 20 off" for this scenario (b, c, d, e, f true but a false), applying "Free shipping" instead.

## Constraints / Guardrails
- Must use the shared promotion evaluation sequence
- Cannot override the priority order of conditions
- Must accept the shared skill's output as final determination

## Output
Promotion result from shared evaluation: "Free shipping" for this scenario, or alternative promotions if conditions change
