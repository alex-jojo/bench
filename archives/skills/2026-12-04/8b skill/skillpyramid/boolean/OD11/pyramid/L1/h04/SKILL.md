---
name: od-od11-h04
description: |
  Evaluates promotions using a prioritized condition schema with specific promotion mappings for subtotal and store-brand triggers.
---

# Order Promotion Evaluation (OD-od11-h04)

## Purpose
Determines promotions by evaluating conditions in priority order using a shared schema, with specific mappings for subtotal and store-brand triggers.

## When to Use
- Need to prioritize subtotal (d) or store-brand (e) conditions when membership/app conditions fail
- Default fallback required for unqualified cases
- Promotion mapping: d → "CNY 20 off", e → "Free shipping", f → "Free shipping"

## Inputs / Expected Context
- Observations: a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (weekend)
- Condition order: a > b > c > d > e > f
- Promotion mapping: d → "CNY 20 off", e → "Free shipping", f → "Free shipping"

## Workflow
1. [reuse skill: condition-order-prioritization-schema | when: conditions a-b-c-d-e-f | provides: promotion selection]
   - Pass condition order: a > b > c > d > e > f
   - Pass promotion mapping: d → "CNY 20 off", e → "Free shipping", f → "Free shipping"
   - Use default "No promotion" if all conditions fail

## Verification
- Confirm "CNY 20 off" when subtotal ≥200
- Validate "Free shipping" for store-brand items or weekend orders
- Ensure "No promotion" applies when all conditions fail

## Constraints / Guardrails
- Must follow fixed condition order a > b > c > d > e > f
- Promotion mapping must include d, e, f with specified labels
- Default "No promotion" must be distinct from other options
- Cannot assume conditions not explicitly stated in observations

## Output
Selected promotion label from: ["CNY 20 off", "Free shipping", "No promotion"]
