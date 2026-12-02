---
name: od-od11-h05
description: |
  Applies "CNY 20 off" promotion using the standardized condition-evaluation schema when subtotal ≥200 (fact d) is the first true condition.
---

# OD-od11-h05 Promotion Rule

## Purpose
Applies the "CNY 20 off" promotion when the merchandise subtotal meets the CNY 200 threshold and is evaluated before other conditions via the shared prioritization schema.

## When to Use
- The order subtotal (fact d) is ≥200
- Fact d is prioritized before other conditions (e, f) in the schema
- No higher-priority conditions (a, b, c) are true

## Inputs / Expected Context
- Observations: a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (weekend)
- Condition order: d > e > f (prioritized sequence)
- Promotion mapping: d → "CNY 20 off"

## Workflow
1. [reuse skill: condition-order-prioritization-schema | when: d > e > f | provides: promotion selection]
2. Confirm fact d is true and prioritized
3. Return "CNY 20 off" as promotion

## Verification
- Validate fact d's subtotal meets ≥200 threshold
- Ensure no higher-priority conditions override
- Confirm "CNY 20 off" is selected when d is first true

## Constraints / Guardrails
- Requires fact d to be explicitly prioritized
- Does not handle promotions for e or f
- Default remains "No promotion" if d is false

## Output
"CNY 20 off" promotion label
