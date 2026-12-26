---
name: od-od11-h12
description: |
  Evaluates promotion eligibility using the condition-order-prioritization-schema with specific condition combinations and default fallback.
---

# Promotion Evaluation for OD-od11-h12

## Purpose
Determines the applicable promotion by evaluating customer order conditions against a prioritized schema, defaulting to "No promotion" if no conditions are met.

## When to Use
- Orders with specific combinations of facts (a, b, c, d, e, f)
- Requires strict condition ordering and default fallback logic

## Inputs / Expected Context
- Observations: a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (weekend)
- Condition order: a > b > c > d > e > f (or other fixed sequence)
- Promotion mapping: condition → label (e.g., a → "Double points", d → "CNY 20 off")

## Workflow
1. [reuse skill: condition-order-prioritization-schema | when: a, b, c, d, e, f | provides: promotion selection]
2. Validate output against observed feedback to confirm correctness

## Verification
- Confirm "No promotion" is selected when all conditions are false
- Ensure condition order consistency with schema
- Check default fallback behavior

## Constraints / Guardrails
- Must use all six facts exactly once in conditions
- Default must be distinct from all condition mappings
- Condition order determines outcome, not individual fact truth

## Output
Selected promotion label from: ["Double points", "CNY 20 off", "Free shipping", "No promotion"]
