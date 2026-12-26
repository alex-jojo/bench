---
name: od-od11-h14
description: |
  Determines promotion using the condition-order-prioritization-schema with specific fact combinations and feedback validation.
---

# OD-od11-h14 Promotion Evaluation

## Purpose
Applies the condition-order-prioritization-schema to determine promotion with specific fact combinations and feedback validation.

## When to Use
- All six facts (a, b, c, d, e, f) are present
- Conditions are structured to exclude combinations that could trigger a promotion
- Default fallback is required when no conditions are met

## Inputs / Expected Context
- Observations: a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (weekend)
- Condition order: [a, b, c, d, e, f] (or other fixed sequence)
- Promotion mapping: a → "Double points", b → "CNY 20 off", c → "Free shipping", d → "No promotion"

## Workflow
1. [reuse skill: condition-order-prioritization-schema | when: facts a,b,c,d,e,f are present | provides: promotion selection]
2. Validate that the promotion mapping excludes active combinations
3. Confirm default "No promotion" applies when conditions are structured to exclude active combinations

## Verification
- Confirm schema returns "No promotion" when all conditions are false
- Ensure facts a,b,c,d,e are true and f is false
- Validate feedback confirms default selection without promotion triggers

## Constraints / Guardrails
- Must use all six facts exactly once in conditions
- Promotion mapping must explicitly exclude active combinations
- Default must be distinct from condition mappings
- Condition order determines outcome, not individual fact truth

## Output
Promotion label: "No promotion" (default when all conditions are false)
