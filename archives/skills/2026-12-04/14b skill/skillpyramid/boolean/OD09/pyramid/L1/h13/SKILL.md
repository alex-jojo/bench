---
name: od-od09-h13
description: |
  Apply "CNY 20 off" when promotion evaluation reaches third condition (weekend + app placement)
---

# Apply CNY 20 Off Based on Promotion Evaluation

## Purpose
Trigger "CNY 20 off" promotion when the shared promotion evaluation sequence resolves to the third condition (f AND c).

## When to Use
When the promotion evaluation sequence (a AND b → d AND e → f AND c) resolves to the third condition (f AND c).

## Inputs / Expected Context
- Boolean values for facts a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand), f (weekend)

## Workflow
[reuse skill: evaluate-promotion-conditions | when: promotion evaluation | provides: promotion selection]
- The shared promotion evaluation sequence determines the correct promotion based on priority order
- This skill only applies when the evaluation resolves to "CNY 20 off" (f AND c)

## Verification
Confirm the shared promotion evaluation sequence correctly identifies "CNY 20 off" as the third condition (f AND c) in the priority order.

## Constraints / Guardrails
- Must not override the shared promotion evaluation sequence
- Only applies when the third condition (f AND c) is true
- Cannot assume other conditions (b AND e) are relevant

## Output
"CNY 20 off" promotion when the shared evaluation sequence resolves to this condition, otherwise no promotion is applied
