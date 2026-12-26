---
name: od-od11-h17
description: |
  Applies "CNY 20 off" promotion when subtotal meets condition d, using shared prioritization logic
---

# OD-od11-h17 Promotion Rule

## Purpose
Applies the "CNY 20 off" promotion when the merchandise subtotal meets the CNY 200 threshold.

## When to Use
- Subtotal condition (d) is the highest-priority applicable condition
- Other conditions (a, b, c, e, f) are irrelevant or unmet
- Default promotion should only apply if all conditions fail

## Inputs / Expected Context
- Observations: a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (weekend)
- Condition order: d > [other conditions]
- Promotion mapping: d → "CNY 20 off"

## Workflow
[reuse skill: condition-order-prioritization-schema | when: d is true | provides: "CNY 20 off"]
Evaluate conditions in specified order
Apply first true condition's mapped promotion
If all conditions false, use default promotion
Validate against feedback to confirm correctness

## Verification
- Confirm "CNY 20 off" is selected when d is true
- Ensure no other conditions override this promotion
- Validate default behavior when d is false

## Constraints / Guardrails
- Only applies when d is the first true condition
- Requires condition-order-prioritization-schema to handle fallbacks
- Cannot override promotion mappings defined in the schema

## Output
"CNY 20 off" promotion when subtotal ≥200, otherwise follows schema default
