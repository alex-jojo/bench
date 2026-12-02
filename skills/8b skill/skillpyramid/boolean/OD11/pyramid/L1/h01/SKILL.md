---
name: od-od11-h01
description: |
  Evaluates promotion based on customer facts using the condition-order-prioritization-schema with specific condition mappings.
---

# Promotion Evaluation for Store Conditions

## Purpose
Selects a promotion by evaluating customer facts in a fixed order, applying the first true condition's mapped promotion, and using a default if none are met.

## When to Use
- Promotions depend on combinations of customer facts (e.g., membership, order channel, subtotal)
- Conditions must be explicitly ordered with priority
- Default fallback is required for unqualified cases

## Inputs / Expected Context
- Observations: a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (weekend)
- Condition order: a > b > c > d > e > f
- Promotion mapping: a → "Double points", b → "CNY 20 off", c → "Free shipping", d → "CNY 20 off", e → "Free shipping", f → "No promotion"

## Workflow
[reuse skill: condition-order-prioritization-schema | when: conditions are evaluated | provides: promotion selection]
1. Pass condition order and promotion mapping to the schema
2. Schema evaluates conditions in sequence and returns selected promotion

## Verification
- Confirm first true condition's promotion matches observed label
- Ensure default applies when all conditions are false
- Check condition order consistency

## Constraints / Guardrails
- Conditions must use all six facts exactly once
- Promotion mapping must be explicitly defined
- Default must be distinct from all condition mappings
- Condition order determines outcome, not individual fact truth

## Output
Selected promotion label from: ["Double points", "CNY 20 off", "Free shipping", "No promotion"]
